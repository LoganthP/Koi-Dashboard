"""Offline renderer regression checks; never rely on fake counts in deployment."""
import unittest
import datetime as dt
from unittest.mock import patch
from PIL import Image
from generate_evolution import render, get_github_stats, REPOS


def example(growth, names):
    return {'growth':growth,'languages':[{'name':n,'color':c,'fraction':1/len(names)} for n,c in names]}

class FishEvolutionTests(unittest.TestCase):
    def test_repository_query_has_balanced_braces(self):
        depth=0
        for character in REPOS:
            if character=='{':
                depth+=1
            elif character=='}':
                depth-=1
                self.assertGreaterEqual(depth,0)
        self.assertEqual(depth,0)

    def test_growth_changes_fish_body_geometry(self):
        tiny=render(example(0,[('Python','#3572A5')]),0).convert('RGBA')
        huge=render(example(1,[('Python','#3572A5')]),0).convert('RGBA')
        def visible_bbox(im):
            return im.getchannel('A').getbbox()
        small=visible_bbox(tiny);large=visible_bbox(huge)
        self.assertGreater(large[2]-large[0],small[2]-small[0])
        self.assertGreater(large[3]-large[1],small[3]-small[1])
    def test_public_api_numbers_feed_evolution(self):
        year=dt.datetime.now(dt.timezone.utc).year
        def fake_graphql(query, variables):
            if 'repositories(first:' in query:
                return {'user':{'repositories':{'pageInfo':{'hasNextPage':False,'endCursor':None},'nodes':[
                    {'isArchived':False,'languages':{'edges':[{'size':1000,'node':{'name':'Python','color':'#3572A5'}},
                                                          {'size':500,'node':{'name':'TypeScript','color':'#3178c6'}}]}}]}}}
            return {'user':{'createdAt':f'{year}-01-01T00:00:00Z',
                 'contributionsCollection':{'contributionCalendar':{'totalContributions':5,
                  'weeks':[{'contributionDays':[{'date':dt.datetime.now(dt.timezone.utc).date().isoformat(),
                                               'contributionCount':5,'contributionLevel':'FOURTH_QUARTILE'}]}]}}}}
        with patch('generate_evolution.gql',side_effect=fake_graphql):
            stats=get_github_stats()
        self.assertEqual(stats['lifetimeContributions'],5)
        self.assertEqual(stats['last7Contributions'],5)
        self.assertEqual(stats['languages'][0]['name'],'Python')
        self.assertAlmostEqual(stats['languages'][0]['fraction'],2/3,places=5)

    def test_language_distribution_changes_image(self):
        a=render(example(.7,[('Python','#3572A5')]),0).convert('RGBA')
        b=render(example(.7,[('JavaScript','#f1e05a')]),0).convert('RGBA')
        self.assertNotEqual(a.tobytes(),b.tobytes())

if __name__=='__main__': unittest.main()
