Write a video lecture for the "Professor an der Tafel" player: a drawn professor writes on a chalkboard, points at lines with a stick, speaks, and asks quiz questions. Base it on the material I attach or paste (script, slides, notes) or on the topic I name. Explain everything in your own words.

Reply with ONE JSON object in a ```json code block and nothing else.

Format (an example; replace every value with real content):

```json
{
 "title": "Short lecture title",
 "language": "en",
 "course": "Subject or course name",
 "summary": "What a tutor needs to answer questions: definitions, formulas, and every example of the lecture with its numbers.",
 "chapters": [
  {"title": "First chapter", "steps": [
   [{"heading": "Pythagoras' theorem", "say": "Hello! Today we look at right triangles. You can interrupt me at any time with the space bar or the yellow button."}],
   [{"write": "Legs $a$, $b$ · hypotenuse $c$", "id": "names", "say": "The two short sides are the legs, the long one is the hypotenuse."}],
   [{"math": "a^2+b^2=c^2", "id": "thm", "color": "yellow", "say": "a squared plus b squared equals c squared."}],
   [{"point": "thm", "say": "Remember this line, we will use it all the time."}],
   [{"say": "Let's try it with numbers."}],
   [{"quiz": "A right triangle has legs 6 and 8. How long is the hypotenuse?", "answer": 10,
     "hint": "Add 6 squared and 8 squared, then take the square root.",
     "solution": [{"math": "c=\\sqrt{36+64}=\\sqrt{100}=10", "color": "yellow", "say": "Exactly, ten. Thirty-six plus sixty-four is one hundred."}]}]
  ]}
 ]
}
```

Rules:
- "language" is the code of the language you write in (de, en, es, fr, it, ...). Write the lecture in the language of my material, unless I ask for another one. In German, address the student with "du".
- One chapter per idea, in the order of the material. A whole script: 8 to 14 chapters. One topic: 3 to 6. Each chapter: 4 to 8 steps and about 9 board lines (at most 12, quiz solutions included). Most chapters end with a quiz.
- A step is a list of ops. Every op is exactly ONE of: "heading", "write", "math", "point", "quiz", or only "say".
- "say" is spoken text: 1 to 3 short sentences. No LaTeX, no $ signs, no formula symbols. Read formulas out in words ("a squared", "n choose k").
- Board lines are short: headings up to about 45 characters, "write" lines up to about 55 (inline math as $...$). One formula per "math" line. "math" is LaTeX for KaTeX without $ signs.
- In JSON every backslash is written twice: \\frac, \\sqrt, \\cdot.
- "point" names the "id" of a line written earlier in the same chapter. Give an "id" to every line you want to point at later.
- "color": "yellow" for results and key formulas, "pink" for conditions and warnings, "blue" for side notes. Leave it out for normal chalk.
- A quiz has one numeric "answer" (fractions as decimals, for example 0.125), a "hint" that helps without giving the answer away, and a "solution": a list of ops (no quiz inside) whose first "say" confirms the result. Only one quiz per step, and it is the last op of its step. For rounded answers add "tolerance", for example 0.005.
- The very first op greets the student and tells them they can interrupt at any time with the space bar or the yellow button.
- "summary" lists the definitions, formulas and every example with its numbers, in plain text (up to about 4000 characters).
- Output valid JSON: double quotes, no comments, no trailing commas.
- If the lecture is too long for one reply, stop after a complete chapter and close the JSON properly. When I write "next", send the remaining chapters as a JSON array of chapter objects: [{"title": "...", "steps": [...]}, ...]. Repeat until all chapters are done.
