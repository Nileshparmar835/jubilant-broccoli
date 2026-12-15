"""Rank ten editorial hook cards and optionally verify the opening of film.json."""
import argparse
import json
import runpy
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
score = runpy.run_path(str(ROOT / '.claude/skills/yt-script/hookscore.py'))['score']
CRITERIA = ('image', 'question', 'stakes', 'payoff', 'voice')


def rank(data):
    cards = data['hooks']
    lang = data['language']
    if lang not in ('en', 'hi', 'hinglish') or not isinstance(cards, list) or len(cards) != 10:
        raise ValueError('Supply en, hi or hinglish and exactly ten hook cards')
    rows, seen = [], set()
    for i, card in enumerate(cards, 1):
        line = card['line']
        if not all(isinstance(card[k], str) and card[k].strip() for k in ('line','frame','answer','angle')):
            raise ValueError(f'Card {i} needs line, frame, answer and angle')
        key = ''.join(c for c in unicodedata.normalize('NFKC', line).casefold()
                      if unicodedata.category(c)[0] in 'LMN')
        if not key or key in seen:
            raise ValueError(f'Empty or repeated line on card {i}')
        seen.add(key)
        marks = [card[k] for k in CRITERIA]
        if any(type(m) is not int or not 0 <= m <= 4 for m in marks):
            raise ValueError(f'Use integer marks 0–4 on card {i}')
        # Require a filmable opening and an earned answer before ranking.
        if min(card['image'], card['payoff']) < 3:
            continue
        rating = sum(marks) * 5
        row = dict(card, id=i, editorial=rating)
        if lang == 'en':
            parts, value, formula, _ = score(line)
            row.update(english=value, diagnostics=parts, formula=formula)
            rating = round(.75 * rating + .25 * value, 2)
        rows.append(dict(row, rating=rating))
    rows.sort(key=lambda r: (-r['rating'], -r['payoff'], len(r['line'].split())))
    top, angles = [], set()
    for row in rows:
        angle = row['angle'].strip().casefold()
        if angle not in angles:
            angles.add(angle)
            top.append(row)
        if len(top) == 3:
            return top
    raise ValueError('Rewrite until three distinct angles pass image and payoff')


def verify(top, film, pick):
    winner = next((r for r in top if r['id'] == pick), None)
    if not winner or not film['beats'] or film['beats'][0]['spoken'].strip() != winner['line'].strip():
        raise ValueError('First spoken beat must match the selected finalist by original card ID')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cards', type=Path)
    parser.add_argument('--film', type=Path)
    parser.add_argument('--pick', type=int)
    args = parser.parse_args()
    if (args.film is None) != (args.pick is None):
        parser.error('Supply --film and --pick together')
    try:
        top = rank(json.loads(args.cards.read_text(encoding='utf-8')))
        if args.film:
            verify(top, json.loads(args.film.read_text(encoding='utf-8')), args.pick)
        print(json.dumps(top, ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError, OSError, AttributeError) as error:
        parser.error(str(error))
