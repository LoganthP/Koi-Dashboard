#!/usr/bin/env python3
"""Deterministic, GitHub-data-driven pixel koi. No third-party secrets or network deps.

Public contribution calendar totals from GitHub GraphQL, repo language byte counts
from GitHub GraphQL, rendered with Pillow. Fails closed rather than inventing data.
"""
import datetime as dt
import json
import math
import os
import pathlib
import sys
import urllib.request
from collections import Counter

from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'koi'
OUT.mkdir(exist_ok=True)
USER = os.getenv('KOI_USERNAME', os.getenv('GITHUB_REPOSITORY_OWNER', 'LoganthP'))
TOKEN = os.getenv('GH_TOKEN') or os.getenv('GITHUB_TOKEN')
ENDPOINT = 'https://api.github.com/graphql'

LANG_COLORS = {
    'TypeScript':'#3178c6','JavaScript':'#f1e05a','Python':'#3572A5',
    'HTML':'#e34c26','CSS':'#563d7c','Rust':'#dea584','Go':'#00ADD8',
    'Java':'#b07219','C++':'#f34b7d','C':'#555555','C#':'#178600',
    'Ruby':'#701516','PHP':'#4F5D95','Kotlin':'#A97BFF',
    'Dart':'#00B4AB','Swift':'#F05138','Shell':'#89e051',
    'Jupyter Notebook':'#DA5B0B','Vue':'#41b883','SCSS':'#c6538c'
}

def gql(query, variables):
    if not TOKEN:
        raise RuntimeError('GH_TOKEN is required; do not silently create fabricated fish data')
    payload = json.dumps({'query': query, 'variables':variables}).encode('utf-8')
    req = urllib.request.Request(ENDPOINT, payload, headers={
        'Authorization':'Bearer '+TOKEN, 'Accept':'application/vnd.github+json',
        'User-Agent':'koi-evolution-dashboard', 'Content-Type':'application/json'})
    with urllib.request.urlopen(req, timeout=35) as resp:
        data=json.load(resp)
    if data.get('errors'):
        raise RuntimeError('GraphQL: '+str(data['errors'])[:600])
    return data['data']

QUERY='''query ($login:String!, $from:DateTime!, $to:DateTime!) {
 user(login:$login) { createdAt contributionsCollection(from:$from, to:$to) {
 contributionCalendar { totalContributions weeks { contributionDays { date contributionCount contributionLevel } } }
 } } }'''
REPOS='''query ($login:String!, $after:String) {
 user(login:$login) { repositories(first:50, after:$after, privacy:PUBLIC, ownerAffiliations:OWNER, isFork:false) {
 pageInfo {hasNextPage endCursor} nodes {isArchived languages(first:12, orderBy:{field:SIZE,direction:DESC}) {
 edges {size node {name color}} } } } } } }'''

def get_github_stats():
    now=dt.datetime.now(dt.timezone.utc)
    first_year=now.year
    year_start=dt.datetime(first_year,1,1,tzinfo=dt.timezone.utc)
    # start at account creation, avoiding unnecessary annual requests
    first_response=gql(QUERY, {'login':USER, 'from':year_start.isoformat(), 'to':now.isoformat()})
    account=first_response.get('user')
    if not account:
        raise RuntimeError('GitHub user not found: '+USER)
    account_year=dt.datetime.fromisoformat(account['createdAt'].replace('Z','+00:00')).year
    account_year=max(account_year,2008)
    contributions=[]
    for year in range(account_year,now.year+1):
        start=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
        end=min(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-dt.timedelta(seconds=1),now)
        user=(first_response if year==now.year else gql(QUERY,{'login':USER,'from':start.isoformat(),'to':end.isoformat()}))['user']
        calendar=user['contributionsCollection']['contributionCalendar']
        for week in calendar['weeks']:
            for day in week['contributionDays']:
                if str(day['date'])[:4]==str(year):
                    contributions.append({'date':day['date'],'count':int(day['contributionCount'])})
    # Safety: deduplicate dates at year boundaries
    by_date={c['date']:c['count'] for c in contributions}
    total=sum(by_date.values())
    cutoff=(now.date()-dt.timedelta(days=364)).isoformat()
    recent=sum(v for k,v in by_date.items() if k>=cutoff)
    last7cutoff=(now.date()-dt.timedelta(days=6)).isoformat()
    last7=sum(v for k,v in by_date.items() if k>=last7cutoff)
    lang_bytes=Counter()
    after=None
    while True:
        data=gql(REPOS,{'login':USER,'after':after})
        if not data['user']:
            raise RuntimeError('User missing in repo query')
        repos=data['user']['repositories']
        for repo in repos['nodes']:
            if repo['isArchived']: continue
            for edge in repo['languages']['edges']:
                lang_bytes[edge['node']['name']]+=int(edge['size'])
        if not repos['pageInfo']['hasNextPage']:break
        after=repos['pageInfo']['endCursor']
    lang_bytes=dict(lang_bytes.most_common())
    # Smooth logarithmic growth: 0-30 => noticeable juvenile; >2000 => large adult.
    growth=min(1.0,math.log1p(total)/math.log1p(2500)) if total else 0.0
    stage=min(5, int(growth*5.99))
    overall=sum(lang_bytes.values())
    langlist=[{'name':k,'bytes':v,'fraction':round(v/overall,6),
               'color':LANG_COLORS.get(k,'#9da6b8')} for k,v in lang_bytes.items() if overall]
    return {'username':USER,'generatedAt':now.isoformat(), 'source':'GitHub GraphQL public contribution calendars and public repository language bytes',
            'lifetimeContributions':total,'last365Contributions':recent,'last7Contributions':last7,'growth':round(growth,5),
            'stage':stage, 'languages':langlist[:12], 'trackedLanguages':len(langlist),
            'dateRange':[f'{account_year}-01-01',now.date().isoformat()],
            'definition':'Size is logarithmically mapped from lifetime GitHub public contributions; scales are weighted by public repository language bytes; gold dorsal markers represent recent 7-day contributions. Not per-commit language attribution.'}


def color(h):return tuple(int(h[j:j+2],16) for j in (1,3,5))

def render(stats, phase):
    # Pixel canvas: deliberately low-res then nearest-neighbor upscale.
    im=Image.new('RGBA',(240,160),(0,0,0,0));d=ImageDraw.Draw(im,'RGBA')
    grow=stats['growth']; length=int(70+94*grow); thick=int(18+17*grow)
    cx=116+int(math.sin(phase*2*math.pi)*3);cy=80+int(math.sin(phase*2*math.pi)*2)
    x1=cx-length//2;x2=cx+length//2
    tailwave=int(math.sin(phase*2*math.pi)*9)
    # fins + tail, layered behind body
    d.polygon([(x1+7,cy),(x1-27,cy-21+tailwave),(x1-22,cy+tailwave),(x1-27,cy+21+tailwave)],fill=(74,153,178,220),outline=(25,69,88,245))
    d.polygon([(cx-18,cy-thick//2+5),(cx-47,cy-thick-17),(cx+2,cy-thick//2)],fill=(73,154,170,225))
    d.polygon([(cx-18,cy+thick//2-5),(cx-47,cy+thick+17),(cx+2,cy+thick//2)],fill=(73,154,170,225))
    # silhouette with proportional body geometry
    top=[(x1+4,cy-3),(x1+22,cy-thick+5),(cx-13,cy-thick),(cx+15,cy-thick+2),(x2-16,cy-thick+8),(x2,cy-4)]
    bot=[(x2,cy+4),(x2-16,cy+thick-8),(cx+15,cy+thick-2),(cx-13,cy+thick),(x1+22,cy+thick-5),(x1+4,cy+3)]
    d.polygon(top+bot,fill=(227,235,229,255),outline=(52,77,91,255),width=2)
    # Preserve colored body while pixels change in meaningful, deterministic language shares.
    languages=stats['languages'][:7] or [{'name':'Unknown','fraction':1,'color':'#9da6b8'}]
    totalshare=sum(x['fraction'] for x in languages)
    intervals=[]; acc=0
    for l in languages:
        acc+=l['fraction']/totalshare if totalshare else 0
        intervals.append((acc,l))
    for x in range(x1+20,x2-14,5):
        # tapered row count by x position
        t=(x-(x1+20))/max(1,length-34)
        taper=max(.25,math.sin(math.pi*t)**.6)
        maxy=int((thick-4)*taper)
        for yy in range(cy-maxy,cy+maxy,5):
            normalized=(x-(x1+20))/max(1,length-34)
            # fractional distribution along body, gently dither by row so scales blend
            frac=(normalized+((yy-cy)//5%3)*.012)%1
            selection=next((l for edge,l in intervals if frac<=edge),languages[-1])
            rgb=color(selection['color']);d.rectangle((x,yy,x+3,yy+3),fill=(*rgb,234))
    # A row of bright gold dorsal markers encodes the latest seven calendar days.
    # No markers if there were no recent contributions; caps at twelve visible pixels.
    last7=max(0,int(stats.get('last7Contributions',0)))
    for index in range(min(12,last7)):
        px=x1+23+index*max(4,(length-45)//12)
        peak=cy-int((thick-5)*max(.3,math.sin(math.pi*(px-x1)/max(1,length))))
        d.rectangle((px,peak,px+3,peak+3),fill=(255,204,103,255))
    # luminous dorsal highlighting and individual gill bands
    d.line([(x1+23,cy-thick+7),(cx,cy-thick+3),(x2-17,cy-thick+10)],fill=(245,249,240,200),width=2)
    d.arc((x2-30,cy-12,x2-12,cy+12),70,290,fill=(76,100,108,220),width=2)
    # face: eyes and mouth
    d.ellipse((x2-17,cy-9,x2-13,cy-5),fill=(20,39,49,255))
    d.ellipse((x2-17,cy+5,x2-13,cy+9),fill=(20,39,49,255))
    d.line((x2-4,cy-2,x2+3,cy-2),fill=(54,73,82,255),width=2)
    d.line((x2-4,cy+2,x2+3,cy+2),fill=(54,73,82,255),width=2)
    return im.resize((720,480),Image.Resampling.NEAREST).convert('P',palette=Image.Palette.ADAPTIVE,colors=128)


def main():
    if '--fixture' in sys.argv:
        stats={'username':USER,'generatedAt':'fixture','source':'test fixture','lifetimeContributions':1052,
               'last365Contributions':400,'last7Contributions':17,'growth':math.log1p(1052)/math.log1p(2500),'stage':4,
               'languages':[{'name':'TypeScript','bytes':250,'fraction':.5,'color':'#3178c6'},
                            {'name':'Python','bytes':150,'fraction':.3,'color':'#3572A5'},
                            {'name':'JavaScript','bytes':100,'fraction':.2,'color':'#f1e05a'}], 'trackedLanguages':3,
               'definition':'Fixture only'}
    else: stats=get_github_stats()
    frames=[render(stats,i/12) for i in range(12)]
    frames[0].save(OUT/'koi.gif',save_all=True,append_images=frames[1:],duration=120,loop=0,optimize=False,disposal=2,transparency=0)
    (OUT/'evolution.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print('Generated',OUT/'koi.gif','from',stats['lifetimeContributions'],'contributions with',stats['trackedLanguages'],'languages')

if __name__=='__main__':main()
