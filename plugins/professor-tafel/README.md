# professor-tafel

Turns any study material (a PDF script, slides, notes) or just a topic into an interactive video lecture page. A drawn professor, male or female, writes on a chalkboard live, points at the lines with a stick, speaks with subtitles and sets exercises. The student can interrupt at any time with the space bar or the yellow button and talk like with an online tutor, by voice or by typing; "continue" resumes the lecture.

## Install

In the Claude app: *Customize* > *Plugins* > *Add* > *Add marketplace*, enter `Stefan951-alt/professor-tafel`, then install **professor-tafel**. In Claude Code:

```
/plugin install professor-tafel --marketplace Stefan951-alt/professor-tafel
```

(On older versions of Claude Code: `/plugin marketplace add Stefan951-alt/professor-tafel`, then `/plugin install professor-tafel@professor-tafel`.)

Other AIs: the skill in `skills/professor-tafel` follows the SKILL.md format, so Codex, Gemini CLI, GitHub Copilot and Cursor can use it from their skills folder. The Gemini app and ChatGPT take the ZIP from https://stefan951-alt.github.io/professor-tafel/professor-tafel-skill.zip. Without any skill support, the player at https://stefan951-alt.github.io/professor-tafel/ gives a prompt to paste into any AI.

## How to use

Ask for a lecture, for example "Turn this script into a lecture with the professor at the chalkboard" or "Erklär mir Bayes wie eine Professorin an der Tafel". The AI writes the lecture as JSON and builds one self-contained HTML page with `scripts/build.py`. In Claude it publishes the page as an artifact with the voice, dictation and conversation capabilities. Elsewhere it hands over the HTML file, or, where it can't run scripts, the JSON for the player.

In the settings menu the student picks a professor (Professor) or a female professor (Professorin). With browser voices the figure follows the voice the student picks. Outside Claude, the student talks with the professor after connecting their own AI in the page ("KI verbinden": Google Gemini, OpenAI, Anthropic, OpenRouter or an OpenAI-compatible service).

## What data it sends

In Claude, what the student says or types goes to Claude together with the board content, through the viewer's Claude account; voice and dictation also run through Claude. In a browser with the student's own AI key, questions and lecture content go straight to the provider they chose; the key stays in their browser. Without an AI nothing is sent; the browser's own voice is used, and Chrome's speech recognition sends audio to Google. The page loads KaTeX from cdnjs.cloudflare.com and fonts from Google Fonts, and keeps progress in the browser's localStorage. The build script runs locally and sends nothing.

## Deutsch

Macht aus Skripten, Folien, Notizen oder einem Thema eine interaktive Video-Vorlesung mit einem Professor oder einer Professorin an der Kreidetafel. Man kann jederzeit mit der Leertaste oder dem gelben Knopf unterbrechen und reden wie mit einem Online-Tutor. Funktioniert mit jeder KI: als Plugin in Claude, als Skill in anderen KIs oder über den Player mit einem Prompt zum Kopieren.

Copyright (c) 2026 Stefan951-alt. Licensed under PolyForm Strict 1.0.0 (noncommercial use only, no copying, changes or redistribution). See LICENSE.
