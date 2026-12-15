# YouTube production

Run from the repository root in Claude Code. The 11 upstream commands are installed locally.
Use /yt-plan and /yt-viral for ideas, /yt-script for scripting, /yt-shorts for transcripts,
 /yt-edit and /yt-chapters for longer edits, /yt-package and /yt-seo for packaging,
and /yt-comment, /yt-audit and /yt-retention after release. The added /viral-short command
coordinates the studio. It needs an agent to write and review the creative material.

1. Run `python new_video.py "Last Stop"` and fill episodes/Last-Stop/hooks.json following example.json. Use an ASCII slug for Hindi titles and edit the displayed title in film.json.
2. Run `python tools/shortlist.py episodes/Last-Stop/hooks.json`. Original IDs start at 1. Score image, question, stakes, payoff and voice from 0 to 4. The five marks are equally weighted. Image and payoff must each reach 3. The English ranking gives 25% weight to the upstream hookscore diagnostic. Hindi and Hinglish use only editorial marks because the English word lists miss Hindi. The figures are creative judgments, never estimates of reach.
3. Set the first spoken beat to a finalist. Check it with `python tools/shortlist.py episodes/Last-Stop/hooks.json --film episodes/Last-Stop/film.json --pick 2` using your chosen ID.
4. Follow CLAUDE.md for preview and local export. The check covers spoken text. Review the first shot, timing and final answer yourself.
5. Run `python -m unittest discover -s tests -p test_shortlist.py` to check the integration.

[YouTube Agent Skill](https://github.com/Jakeschincariol/youtube-agent-skill/tree/a2feb2104981a375ffd4f87ee04f4f5344ac43c6) by Jake Schincariol, [MIT](LICENSE). Original skill folders are in .claude/skills/yt-*. The original profile template is voice-template.md. The studio profile is .claude/youtube/voice.md.
