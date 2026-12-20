---
name: professor-tafel
description: Turns lecture notes, slides, a PDF script, a book chapter or just a topic into an interactive video lecture page. A drawn professor (male or female) at a chalkboard writes formulas live, points at them with a stick, speaks with subtitles and sets quiz questions, and the student can interrupt at any time and talk to the professor like an online tutor. Use when someone wants to learn or teach a topic step by step with a professor at the board, asks for a lecture video, an online tutor or a chalkboard explanation ("Professor an der Tafel", "erklär mir das wie ein Professor"), or wants their study material turned into an interactive lesson. Any subject, any language.
license: PolyForm Strict 1.0.0. Copyright (c) 2026 Stefan951-alt. Noncommercial use only, no copying, changes or redistribution. See LICENSE.
---

# Professor an der Tafel

You turn material into a **lecture file** (JSON), build it into one self-contained HTML page with the bundled script, and deliver the page.

The page plays like a video: chapters, timeline, speed, subtitles, fullscreen. The professor writes each board line live while speaking, walks over and points at earlier lines, and the camera zooms in. Quizzes stop the lecture until the student answers. With Space or the yellow button the student interrupts and talks (voice or typing): the professor answers in short spoken steps, writes new lines or points at old ones, checks understanding, and "weiter" / "continue" resumes the lecture.

Where it runs:

| | As a Claude artifact | As an HTML file or on the player website |
|---|---|---|
| Lecture, board, subtitles, quizzes | yes | yes |
| Voice | Claude voice (`tts`) | the browser's voices |
| Talking to the professor | yes (`sample`, `dictation`) | yes, once the student connects their own AI in the page ("KI verbinden": Google Gemini, OpenAI, Anthropic, OpenRouter or an OpenAI-compatible service such as Ollama). The key stays in their browser. |

The student chooses who teaches in the settings menu: a professor (Professor) or a female professor (Professorin). The figure follows the voice: with a male browser voice the professor stands at the board, with a female voice the Professorin. Claude's voices don't say whether they sound male or female, so in Claude the student picks the teacher once per voice and the page remembers it. A lecture can set who appears first with `"teacher": "female"` or `"male"`.

This skill works with any agent that reads SKILL.md files (Claude, Codex, Gemini CLI, GitHub Copilot, Cursor and others). Chat apps without a terminal can still use it: see "Delivering the page".

## Files in this skill

- `scripts/build.py`: validates a lecture file and builds the page. `--check` only validates, `--ui-template` prints the UI texts for translation.
- `assets/professor.html`: the page template (the professor engine). Do not edit it for a single lecture. The ZIP for chat apps leaves it out: there, deliver the lecture JSON for the player (see "Delivering the page").
- `assets/any-ai-prompt.md`: the prompt the player page gives to any AI so that it writes a lecture file.
- `assets/ui-en.json`: English UI texts, keyed by the German originals.
- `references/lecture-format.md`: **the lecture format. Read it before writing a lecture.**
- `examples/kombinatorik.json` (German, 13 chapters) and `examples/pythagoras-en.json` (English, 4 chapters): complete lectures to copy the style from.

## Workflow

1. **Read the material.** Use what the user gave you: a PDF, slides, notes, a pasted text, a link. If they only name a topic, build it from your own knowledge. If level or scope is unclear (school or university, one topic or the whole script), pick the most likely reading, say which one you picked, and go on.
2. **Plan the chapters.** One idea per chapter, in the order of the material. A whole script: 8 to 14 chapters. One topic: 3 to 6. Each chapter: 4 to 8 steps and about 9 board lines (12 at most). Most chapters end with a quiz.
3. **Write the lecture file** as described in `references/lecture-format.md`, and save it as `lecture.json` (a short file name from the title is fine too) in your working folder.
4. **Build:**
   ```bash
   python3 "${CLAUDE_SKILL_DIR}/scripts/build.py" lecture.json lecture.html
   ```
   `CLAUDE_SKILL_DIR` is this skill's folder. Where it is not set (for example in a chat sandbox), use the folder this SKILL.md is in. Fix every error and rebuild; read the warnings and fix the ones that matter (long board lines, LaTeX in spoken text, too many lines in a chapter).
5. **Deliver** (next section) and tell the user how to use it: Space or the yellow button to interrupt and talk, K to pause, arrow keys to step, F for fullscreen, "weiter" or "continue" to go on.
6. **Offer one follow-up**, such as more exercises, a slower pace or another language. To change anything, edit the JSON, rebuild and republish the same artifact.

## Delivering the page

**If you can publish an HTML artifact from a file** (for example the Claude artifact tools `publish_files` and `declare_capabilities`):

1. Publish `lecture.html` as `index.html`, titled with the lecture title.
2. Then declare the capabilities `{"sample": {}, "tts": {}, "dictation": {}}` on that artifact (read its current declaration first if the tools ask for it). Order matters: publish first, then declare.
3. Give the user the link. The artifact starts private; they decide whom to share it with.

To update it later: rebuild, then republish to the same artifact. The declared capabilities stay.

**Otherwise, if you can run Python and save files,** save `lecture.html` where the user can get it (their project folder, or your outputs folder in a chat) and tell them to open it in Chrome, Edge or Safari. Outside Claude the professor speaks with the browser's voice; to talk with the professor, the student clicks "KI verbinden" (connect an AI) in the page and enters their own API key. A free Google Gemini key from Google AI Studio is enough.

**If you cannot run scripts at all** (for example in a chat app without code execution), skip the build: give the whole lecture JSON in one ```json code block and tell the user to open the player at https://stefan951-alt.github.io/professor-tafel/, paste the answer there and press "Vorlesung starten". If the lecture is too long for one answer, stop after a complete chapter, close the JSON properly and tell the user to write "next"; then send the remaining chapters as a JSON array of chapter objects. The player joins the parts.

## Writing a good lecture

- **Talk like a good teacher.** Each `say` is 1 to 3 short spoken sentences. Concrete examples first, then the general rule. Refer back to the board ("look at this line").
- **Spoken text is speech.** No LaTeX, no `$`, no symbols in `say`: read formulas out in words ("n choose k", "a squared plus b squared", "n über k").
- **The board is for formulas and key words.** Short lines (text at most about 50 characters, one formula per line). What is written is also said.
- **Point at earlier lines** with `point` when you come back to them. Give those lines an `id`.
- **Colours:** `yellow` for results and key formulas, `pink` for conditions and warnings, `blue` for side notes.
- **Quizzes** have one numeric answer, a hint that helps without giving it away, and a solution that shows the result on the board and confirms it in words. Fractions are fine as answers (`"answer": 0.125`); the student can type `1/8`.
- **Start** with a greeting that also tells the student they can interrupt at any time with Space or the yellow button.
- **`summary`** is the tutor's knowledge when the student asks questions: list the definitions, formulas and every example of the lecture with its numbers.
- **Your own words.** Explain the material in your own words and with your own wording of examples. Do not copy long passages from the user's script or book into the page, especially if the page will be shared.
- **Language:** `"language": "de"` (default) and `"en"` have complete UI texts. For any other language, also add a `"ui"` map: run `build.py --ui-template`, translate the values, keep `{n}`, `{m}` and `{name}`.

## If something looks wrong

- A formula shows red text: the LaTeX is invalid for KaTeX; fix it and rebuild.
- The writing gets small: too many lines in one chapter, or lines that are too long; split them.
- No voice: in Claude the viewer may have switched the voice off; in a browser without voices the subtitles still run on their own timing.
- The page asks to connect an AI: it runs outside Claude, or the capabilities were not declared. Outside Claude that is expected: the student connects their own AI with "KI verbinden".
- The wrong teacher stands at the board: the student switches between Professor and Professorin in the settings menu (the "1×" button).
