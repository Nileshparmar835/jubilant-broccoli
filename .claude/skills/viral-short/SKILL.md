---
name: viral-short
description: Create a complete original animated YouTube Short from a topic, with ten opening ideas, three scored finalists, a script, storyboard, local render and upload copy. Supports English, Hindi and Hinglish.
---

# From topic to finished Short

Follow CLAUDE.md for production. Read each named skill in .claude/skills/<name>/SKILL.md.
Use the user's voice profile when available, otherwise .claude/youtube/voice.md.
Do not require analytics, paid services or sample videos. Respect narrower requests such as hooks only.

1. Establish the viewer, their question and the payoff in one sentence each. For a source transcript use yt-shorts to isolate a self-contained moment. For new subjects use yt-viral when comparable public data is available. Record URLs, dates and uncertainties in research.md. Without live evidence, label ideas as hypotheses. Use viral-animated-script for original stories, ricks-style-hindi-script for true Hindi stories. Never invent facts or dialogue as evidence.
2. Run new_video.py once for a new film. Use yt-script and its hooks.json to draft ten genuinely different cold opens for the same promise. Save hooks.json inside the episode using docs/youtube/example.json as schema. Give each a concrete first shot and the exact later answer. Group variants of the same device under the same angle. Read each line aloud before scoring.
3. Grade each criterion from 0 (absent) through 2 (needs work) to 4 (immediately clear). Image measures whether frame one shows the conflict, question whether one precise unknown remains, stakes what the character can lose, payoff how completely the story resolves the line, voice how easily the narrator can say it. Discard unsupported claims before scoring. For Hindi or Hinglish, check spoken rhythm, natural code switching and comprehension with the intended voice. Never translate to inflate a score.
4. Run `python tools/shortlist.py episodes/<Title>/hooks.json`. Record all ten lines, the three finalists with scores, the chosen original ID and the reason in hooks.md. Prefer the clearest visual promise when close. The English scorer is a diagnostic. Scores cannot predict views.
5. Put the winner verbatim in beats[0].spoken. Show its frame immediately. Build a timed script with a discovery, a complication that changes the viewer's interpretation, and a visible answer. Remove greetings, repeated setup and any CTA interrupting the reveal. For explainers demonstrate the answer with one worked example. For fiction let the final action reframe the opening. Check with `python tools/shortlist.py episodes/<Title>/hooks.json --film episodes/<Title>/film.json --pick ID`.
6. Continue through the existing voice, storyboard, review and render steps. Check the opening at phone size with sound muted, then with narration. Compare the actual final frame to the promised answer. Repair mismatches before export. Show the script and numbered preview before the final MP4.
7. Use yt-package and yt-seo to write upload.md with three title and cover pairs, one recommended pair, a concise description and relevant keywords. For English run .claude/skills/yt-package/title.py with --title and --thumb. Do not publish. When the creator supplies a retention CSV use yt-retention to link drops to actual lines and recommend one change to test next.
