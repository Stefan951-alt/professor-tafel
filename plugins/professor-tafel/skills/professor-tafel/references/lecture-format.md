# Lecture file format

A lecture is one JSON object in a UTF-8 file. `scripts/build.py` checks it and builds the page.

## Top level

| Key | Needed | Meaning |
|---|---|---|
| `title` | yes | Page title, also shown above the player. |
| `language` | no, default `"de"` | Language code such as `"de"`, `"en"`, `"es"`, `"pt-BR"`. The professor speaks it, the tutor answers in it. `de` and `en` have complete UI texts. |
| `course` | no | Course or subject, told to the tutor (for example `"Linear Algebra 1"`). |
| `summary` | recommended | What the tutor should know when the student asks: definitions, formulas, and every example of the lecture with its numbers. Plain text, up to about 6000 characters. Without it the tutor only sees the board lines. |
| `description` | no | One paragraph for search. Generated from the title and chapters if missing. |
| `teacher` | no, default `"male"` | Who stands at the board at first: `"male"` (Professor) or `"female"` (Professorin). The student can switch in the settings menu, and the figure follows the voice they pick. |
| `ui` | no | UI translations for languages other than de and en (see below). |
| `chapters` | yes | The chapters, in order. |

## Chapters and steps

```json
{"title": "The theorem", "steps": [ [op, op], [op], [op] ]}
```

- Each chapter opens with a title card and an empty board. Board lines then add up until the chapter ends, so plan about 9 lines per chapter (12 at most, counting quiz solutions).
- A **step** is a list of ops (a single op object also works). The ops of a step play one after another. The "next" button skips a step, and the timeline jumps between steps.
- In each op, the board action and the speech happen at the same time: the professor writes the line while saying the `say`.

## Ops

Every op is one of these. `say` is optional on all of them except the "say only" op.

| Op | Example | What happens |
|---|---|---|
| heading | `{"heading": "Laplace probability", "say": "..."}` | A large underlined line, usually first in a chapter. |
| write | `{"write": "Legs $a$, $b$ · hypotenuse $c$", "id": "names", "say": "..."}` | A text line, written live. Inline math goes between `$...$`. |
| math | `{"math": "a^2+b^2=c^2", "id": "thm", "color": "yellow", "say": "..."}` | A formula line in LaTeX for KaTeX, without `$`. |
| point | `{"point": "thm", "say": "..."}` | The professor walks to the line with that `id`, points at it with the stick while speaking, and the camera zooms in. |
| say only | `{"say": "..."}` | The professor just talks. |
| quiz | see below | The lecture stops until the student answers. |

Optional keys on board lines:

- `id`: a name for the line, needed only if a later `point` refers to it. Ids are per chapter, and the line must come before the `point`.
- `color`: `"yellow"` (results, key formulas), `"pink"` (conditions, warnings) or `"blue"` (side notes). Default is white chalk.

Text lines get shrunk to fit the board width. Keep headings under about 48 characters and text lines under about 60 (math inside `$...$` counts less). One formula per math line.

## Quiz

```json
{"quiz": "A right triangle has legs 6 and 8. How long is the hypotenuse?",
 "answer": 10,
 "hint": "Compute 6² + 8² and take the square root.",
 "solution": [
   {"math": "c=\\sqrt{6^2+8^2}=\\sqrt{100}=10", "color": "yellow",
    "say": "Exactly, ten. Thirty-six plus sixty-four is one hundred."}
 ]}
```

- The professor reads the question and an answer box appears. The question text is spoken too, so write it as a readable sentence.
- `answer` is one number. Fractions go in as decimals (`0.125`); the student can still type `1/8`.
- Accepted input: numbers, fractions `1/8`, powers `3^30`, factorials `10!`, products `2·3`, sums, brackets. On German pages `1,5` and `1.000` work; on other pages `1.5` and `1,000`.
- `tolerance` (optional, absolute): how far off an answer may be. Default: exact for whole numbers (relative 10⁻⁹ above 10¹²), otherwise 0.0005. Set it when you ask for rounded values, for example `"tolerance": 0.005` for two decimal places.
- `hint` is shown and spoken on the Hint button and after the second wrong try. It should help without giving the answer away.
- `solution` is a list of ops (no quiz inside). It plays when the answer is right, or when the student asks for the solution. The first solution op should confirm the result in its `say`.
- Only one quiz per step, and it must be the last op of its step.
- During a quiz the student can also ask the tutor for help ("Erklär's mir" / "Explain it to me"); the tutor gives hints, not the answer.

## UI translations

German and English pages need nothing. For another language, run

```bash
python3 scripts/build.py --ui-template
```

It prints every UI text as `"German original": "English"`. Copy it into the lecture as `"ui"`, translate the values into the lecture's language, and keep the placeholders `{n}`, `{m}` and `{name}`. Texts you leave out appear in English.

## Complete small example

```json
{
 "title": "Bayes in 3 minutes",
 "course": "Statistics",
 "language": "en",
 "summary": "Bayes' theorem P(A|B) = P(B|A) P(A) / P(B). Example: disease with prevalence 1 %, test sensitivity 90 %, false positive rate 9 %; P(positive) = 0.009 + 0.0891 = 0.0981, P(ill | positive) = 0.009 / 0.0981, about 0.092.",
 "chapters": [
  {"title": "The formula", "steps": [
   [{"heading": "Bayes' theorem", "say": "Hello! Today: Bayes' theorem. You can interrupt me at any time with the space bar or the yellow button."}],
   [{"math": "P(A\\mid B)=\\dfrac{P(B\\mid A)\\,P(A)}{P(B)}", "id": "bayes", "color": "yellow", "say": "The probability of A given B is the probability of B given A, times the probability of A, divided by the probability of B."}],
   [{"point": "bayes", "say": "It turns a conditional probability around."}]
  ]},
  {"title": "A medical test", "steps": [
   [{"heading": "Is a positive test bad news?", "say": "Let's see why this matters."}],
   [{"write": "Ill: 1 % · test finds 90 % · false alarm 9 %", "say": "One percent of people are ill. The test finds ninety percent of them, and gives a false alarm for nine percent of the healthy."}],
   [{"math": "P(+)=0.01\\cdot0.9+0.99\\cdot0.09=0.0981", "id": "pplus", "say": "First, how likely is a positive test at all? About ten percent."}],
   [{"quiz": "How likely is it to be ill after a positive test? (two decimal places)", "answer": 0.0917, "tolerance": 0.005,
     "hint": "Divide 0.01 · 0.9 by P(+).",
     "solution": [{"math": "P(\\text{ill}\\mid +)=\\dfrac{0.009}{0.0981}\\approx0.09", "color": "yellow", "say": "Right, only about nine percent. Most positive tests are false alarms."}]}]
  ]}
 ]
}
```

## Size guide

- 4 to 8 steps per chapter, about 9 board lines.
- 1 to 3 spoken sentences per op; a long explanation becomes several ops with board lines in between.
- A full script: 8 to 14 chapters, about 10 to 25 minutes. `build.py` prints the estimated length.

## Playing a lecture without building it

The player at https://stefan951-alt.github.io/professor-tafel/ plays a lecture file directly: the student pastes it (text around the JSON is fine), opens a `.json` file, or opens a link with `?lecture=` and the file's URL. Use this when you cannot run `build.py`.

A long lecture may come in parts. The first part is the lecture object as above with the chapters that fit, closed properly after a complete chapter. Every further part is a JSON array of the remaining chapters, for example `[{"title": "…", "steps": […]}, …]`. The player joins all parts the student pastes one below the other. Never repeat a chapter in two parts.
