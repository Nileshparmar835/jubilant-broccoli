import json
import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
api = runpy.run_path(str(ROOT/'tools/shortlist.py'))


class Shortlist(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT/'docs/youtube/example.json').read_text(encoding='utf8'))

    def test_rank_and_verify(self):
        top = api['rank'](self.data)
        self.assertEqual(len(set(c['angle'] for c in top)), 3)
        self.assertIn('english', top[0])
        self.assertNotIn(9, [c['id'] for c in top])
        film = {'beats': [{'spoken': top[1]['line']}]}
        api['verify'](top, film, top[1]['id'])
        with self.assertRaises(ValueError):
            api['verify'](top, film, top[0]['id'])

    def test_hindi(self):
        for lang in ('hi', 'hinglish'):
            self.data['language'] = lang
            for n, card in enumerate(self.data['hooks']):
                card['line'] = f'मेरी ट्रेन प्लेटफ़ॉर्म {n} से गायब कैसे हुई?'
            top = api['rank'](self.data)
            self.assertNotIn('english', top[0])
            self.assertEqual(top[0]['rating'], 100)

    def test_duplicate(self):
        self.data['hooks'][0]['line'] = self.data['hooks'][1]['line'].upper() + '!'
        with self.assertRaises(ValueError):
            api['rank'](self.data)

    def test_count(self):
        self.data['hooks'].pop()
        with self.assertRaises(ValueError):
            api['rank'](self.data)

    def test_no_payoff(self):
        for card in self.data['hooks']:
            card['payoff'] = 1
        with self.assertRaises(ValueError):
            api['rank'](self.data)
