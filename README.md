# Professor an der Tafel

**Deutsch** · [English](#english)

Macht aus jedem Lernstoff eine interaktive Video-Vorlesung. Ein gezeichneter Professor oder eine Professorin schreibt live an die Kreidetafel, zeigt mit dem Zeigestock auf die Zeilen, spricht mit Untertiteln und stellt Übungsaufgaben. Mit der Leertaste oder dem gelben Knopf unterbrichst du jederzeit und redest wie mit einem Online-Tutor: Erklärt wird an der Tafel, mit neuen Zeilen und Zeigen auf alte, bis es sitzt. Mit „weiter“ geht die Vorlesung dort weiter, wo sie war.

Funktioniert mit jeder KI: ChatGPT, Gemini, Claude, Copilot und anderen.

![Professor und Professorin an der Tafel](docs/professor-und-professorin.png)

**Sofort ausprobieren:** [Player öffnen](https://stefan951-alt.github.io/professor-tafel/) · [Beispiel-Vorlesung Kombinatorik](https://stefan951-alt.github.io/professor-tafel/?lecture=examples/kombinatorik.json) · [English example](https://stefan951-alt.github.io/professor-tafel/?lecture=examples/pythagoras-en.json)

## Mit jeder KI nutzen

1. Öffne den [Player](https://stefan951-alt.github.io/professor-tafel/) und klick auf **Prompt kopieren**.
2. Füge den Prompt bei deiner KI ein (ChatGPT, Gemini, Claude, Copilot …) und häng dein Skript, deine Folien oder Notizen an. Oder nenn einfach ein Thema.
3. Kopier die Antwort der KI zurück in den Player und klick auf **Vorlesung starten**.

Kommt die Antwort in mehreren Teilen, schreib der KI „next“ und füge danach alle Teile untereinander ein. Eine fertige Vorlesung kannst du auch als `.json`-Datei öffnen oder per Link teilen: `https://stefan951-alt.github.io/professor-tafel/?lecture=` gefolgt von der Adresse der Datei.

## Mit Professor oder Professorin reden

In Claude geht das von selbst. Überall sonst verbindest du deine eigene KI: Leertaste oder gelber Knopf, dann **KI verbinden**, Anbieter wählen und deinen eigenen API-Schlüssel eingeben.

| Anbieter | Schlüssel | Hinweis |
|---|---|---|
| Google Gemini | [Google AI Studio](https://aistudio.google.com/apikey) | Ein kostenloser Schlüssel reicht. Im Gratis-Tarif darf Google deine Eingaben zur Verbesserung seiner Produkte verwenden. |
| OpenAI (ChatGPT-Modelle) | [platform.openai.com](https://platform.openai.com/api-keys) | Kostet pro Nutzung, das ChatGPT-Abo zählt nicht. Antwortet OpenAI im Browser nicht, nimm OpenRouter (dort gibt es die OpenAI-Modelle auch). |
| Anthropic (Claude) | [platform.claude.com](https://platform.claude.com/docs/en/get-api-key) | Kostet pro Nutzung. |
| OpenRouter | [openrouter.ai](https://openrouter.ai/keys) | Viele Modelle mit einem Schlüssel. |
| Anderer Dienst | zum Beispiel Ollama auf deinem Rechner | OpenAI-kompatibel, Adresse etwa `http://localhost:11434/v1`. Für den Player auf GitHub Pages startest du Ollama mit `OLLAMA_ORIGINS=https://stefan951-alt.github.io`. |

## Professor oder Professorin

Im Einstellungsmenü (Knopf „1×“) wählst du unter **Lehrkraft** zwischen Professor und Professorin. Die Figur folgt der Stimme: Wählst du unter **Stimme** eine männliche Stimme, steht der Professor an der Tafel, bei einer weiblichen die Professorin. Wählst du die Lehrkraft, sucht der Player eine passende Stimme aus. Welche Stimmen es gibt, hängt von Browser und Gerät ab; männlich oder weiblich erkennt der Player am Namen der Stimme.

In Claude verraten die Stimmen nicht, ob sie männlich oder weiblich klingen. Dort stellst du die Lehrkraft einmal pro Stimme ein, und die Seite merkt sich das.

## Als Skill in deiner KI

Mit dem Skill schreibt deine KI die Vorlesung selbst, ohne dass du den Prompt kopierst.

| Wo | So geht's |
|---|---|
| Claude (App und Claude Code) | Plugin installieren, siehe unten. |
| Gemini-App | [`professor-tafel-skill.zip`](https://stefan951-alt.github.io/professor-tafel/professor-tafel-skill.zip) herunterladen. In der Seitenleiste **Customize**, dann **Skills**, **Create** und **Upload** (so heißen die Menüs in der englischen Oberfläche) und die ZIP-Datei wählen. Im Chat mit `/` den Skill aufrufen. Du musst angemeldet und mindestens 18 sein. |
| ChatGPT | In Arbeitsbereichen mit Skills (zum Beispiel Business, Enterprise, Edu) die gleiche ZIP-Datei als Skill hochladen. Bei Plus und Pro gibt es Skills derzeit nicht sicher; dann nimm den Prompt aus dem Player. |
| Codex, Gemini CLI, GitHub Copilot, Cursor | Den Ordner [`plugins/professor-tafel/skills/professor-tafel`](plugins/professor-tafel/skills/professor-tafel) in den Skill-Ordner deines Tools kopieren, zum Beispiel `~/.codex/skills/` (Codex), `~/.gemini/skills/` (Gemini CLI), `.github/skills/` im Projekt (Copilot) oder `~/.cursor/skills/` (Cursor). |

In der Gemini-App und in ChatGPT schreibt die KI die Vorlesung als JSON. Die fügst du im Player ein. Werkzeuge mit Python (Claude, Codex, Gemini CLI, Copilot, Cursor) bauen direkt die fertige HTML-Seite.

## In Claude installieren

**Claude App (claude.ai oder Desktop-App)**

1. *Customize* öffnen, dann *Plugins*, dann *Add* und *Add marketplace*.
2. `Stefan951-alt/professor-tafel` eintragen und das Plugin **professor-tafel** installieren.

Alternativ: die Datei `professor-tafel.zip` über *Upload plugin* hochladen.

**Claude Code**

```
/plugin install professor-tafel --marketplace Stefan951-alt/professor-tafel
```

Bei älteren Versionen von Claude Code: `/plugin marketplace add Stefan951-alt/professor-tafel` und dann `/plugin install professor-tafel@professor-tafel`.

Schreib Claude dann zum Beispiel: „Mach mir aus diesem Skript eine Vorlesung mit dem Professor an der Tafel“ (PDF anhängen) oder „Erklär mir den Satz von Bayes wie eine Professorin an der Tafel“. Claude baut die Seite und gibt dir einen Link zum Artifact oder die HTML-Datei.

**Steuerung:** Leertaste oder gelber Knopf: Stopp und fragen (sprechen oder tippen) · K: Pause · Pfeiltasten: Schritt vor und zurück · F: Vollbild · C: Untertitel. Dazu Kapitel, Zeitleiste und Tempo wie bei einem Video.

## Was wo funktioniert

| | In Claude (als Artifact) | Im Browser (Player oder HTML-Datei) |
|---|---|---|
| Vorlesung, Tafel, Untertitel, Aufgaben | ja | ja |
| Stimme | Claude-Stimme | Stimmen des Browsers |
| Professor oder Professorin | ja, einmal pro Stimme einstellen | ja, die Figur folgt der Stimme |
| Mitreden und Fragen stellen | ja, gesprochen oder getippt | ja, mit deinem eigenen KI-Schlüssel |

## Welche Daten wohin gehen

- **In Claude:** Was du sagst oder schreibst, geht zusammen mit dem Tafelinhalt als Anfrage an Claude, über dein Claude-Konto. Spracheingabe und Stimme laufen ebenfalls über Claude.
- **Im Browser mit eigenem KI-Schlüssel:** Deine Fragen und der Inhalt der Vorlesung gehen direkt von deinem Browser an den gewählten Anbieter, nicht an diese Seite. Es gelten seine Preise und Datenschutzregeln. Der Schlüssel bleibt in deinem Browser: nur für diesen Tab, oder dauerhaft, wenn du „Schlüssel auf diesem Gerät merken“ anhakst. „Trennen“ löscht ihn wieder.
- **Im Browser ohne KI:** Es gehen keine Anfragen raus, außer KaTeX und Schriften (unten). Die Stimme kommt vom Browser oder Betriebssystem; manche Browser nutzen dafür Online-Stimmen ihres Herstellers. Die Spracheingabe nutzt die Spracherkennung des Browsers; Chrome schickt das Audio dafür an Google.
- **Lernstand und eingefügte Vorlesung:** bleiben lokal im Browser (localStorage).
- **Von außen geladen:** KaTeX für die Formeln (cdnjs.cloudflare.com) und Schriften (Google Fonts). Den Player liefert GitHub Pages aus.
- Das Build-Skript läuft lokal und sendet nichts.

## Eine Vorlesung selbst bauen

```
python3 plugins/professor-tafel/skills/professor-tafel/scripts/build.py meine-vorlesung.json
```

Das Format steht in [`lecture-format.md`](plugins/professor-tafel/skills/professor-tafel/references/lecture-format.md), Beispiele liegen in [`examples/`](plugins/professor-tafel/skills/professor-tafel/examples/). `python3 tools/build_docs.py` baut den Player für GitHub Pages neu.

## Lizenz

Copyright (c) 2026 Stefan951-alt. [PolyForm Strict 1.0.0](LICENSE): Jeder darf Professor an der Tafel ansehen und nicht gewerblich nutzen. Kopieren, Weitergeben, Verändern und Verkaufen sind verboten, gewerbliche Nutzung (auch durch Firmen) nur mit schriftlicher Erlaubnis. Selbst erstellte Vorlesungsseiten darfst du unverändert und nicht gewerblich teilen.

---

<a id="english"></a>

# Professor at the chalkboard

Turns any study material into an interactive video lecture. A drawn professor, a man or a woman as you like, writes on a chalkboard live, points at the lines with a stick, speaks with subtitles and sets exercises. Press the space bar or the yellow button to interrupt at any time and talk like with an online tutor: the explanation happens at the board, with new lines and pointing at earlier ones, until it makes sense. Say "continue" and the lecture goes on where it stopped.

Works with any AI: ChatGPT, Gemini, Claude, Copilot and others.

**Try it now:** [open the player](https://stefan951-alt.github.io/professor-tafel/) · [English example lecture](https://stefan951-alt.github.io/professor-tafel/?lecture=examples/pythagoras-en.json) · [German example (combinatorics)](https://stefan951-alt.github.io/professor-tafel/?lecture=examples/kombinatorik.json)

## Use it with any AI

1. Open the [player](https://stefan951-alt.github.io/professor-tafel/) and click **Copy prompt**.
2. Paste the prompt into your AI (ChatGPT, Gemini, Claude, Copilot …) and attach your script, slides or notes, or just name a topic.
3. Paste the AI's answer back into the player and click **Start the lecture**.

If the answer comes in several parts, write "next" to the AI, then paste all parts one below the other. You can also open a finished lecture as a `.json` file or share it by link: `https://stefan951-alt.github.io/professor-tafel/?lecture=` followed by the file's address.

## Talk to the professor

In Claude this works on its own. Everywhere else you connect your own AI: space bar or yellow button, then **Connect AI**, pick a provider and enter your own API key.

| Provider | Key | Note |
|---|---|---|
| Google Gemini | [Google AI Studio](https://aistudio.google.com/apikey) | A free key is enough. On the free tier Google may use your input to improve its products. |
| OpenAI (ChatGPT models) | [platform.openai.com](https://platform.openai.com/api-keys) | Paid per use; a ChatGPT subscription doesn't count. If OpenAI doesn't answer in the browser, use OpenRouter, which has the OpenAI models too. |
| Anthropic (Claude) | [platform.claude.com](https://platform.claude.com/docs/en/get-api-key) | Paid per use. |
| OpenRouter | [openrouter.ai](https://openrouter.ai/keys) | Many models with one key. |
| Another service | for example Ollama on your computer | OpenAI-compatible, address like `http://localhost:11434/v1`. For the player on GitHub Pages, start Ollama with `OLLAMA_ORIGINS=https://stefan951-alt.github.io`. |

## Professor, male or female

In the settings menu (the "1×" button), **Teacher** switches between a man and a woman. The figure follows the voice: pick a male voice under **Voice** and the professor stands at the board, pick a female voice and the Professorin does. Pick the teacher and the player chooses a matching voice. Which voices exist depends on the browser and device; the player tells male from female by the voice's name.

Claude's voices don't say whether they sound male or female. In Claude you set the teacher once for each voice, and the page remembers it.

## As a skill in your AI

With the skill, your AI writes the lecture itself and you don't need to copy the prompt.

| Where | How |
|---|---|
| Claude (app and Claude Code) | Install the plugin, see below. |
| Gemini app | Download [`professor-tafel-skill.zip`](https://stefan951-alt.github.io/professor-tafel/professor-tafel-skill.zip). In the sidebar click **Customize**, then **Skills**, **Create** and **Upload**, and choose the ZIP file. In a chat, type `/` to use the skill. You need to be signed in and 18 or older. |
| ChatGPT | In workspaces that have skills (for example Business, Enterprise, Edu), upload the same ZIP file as a skill. On Plus and Pro, skills aren't reliably available at the moment; use the prompt from the player instead. |
| Codex, Gemini CLI, GitHub Copilot, Cursor | Copy the folder [`plugins/professor-tafel/skills/professor-tafel`](plugins/professor-tafel/skills/professor-tafel) into your tool's skills folder, for example `~/.codex/skills/` (Codex), `~/.gemini/skills/` (Gemini CLI), `.github/skills/` in the project (Copilot) or `~/.cursor/skills/` (Cursor). |

In the Gemini app and in ChatGPT the AI writes the lecture as JSON, which you paste into the player. Tools that run Python (Claude, Codex, Gemini CLI, Copilot, Cursor) build the finished HTML page directly.

## Install in Claude

**Claude app (claude.ai or desktop)**

1. Open *Customize*, then *Plugins*, then *Add* and *Add marketplace*.
2. Enter `Stefan951-alt/professor-tafel` and install the **professor-tafel** plugin.

Or upload `professor-tafel.zip` with *Upload plugin*.

**Claude Code**

```
/plugin install professor-tafel --marketplace Stefan951-alt/professor-tafel
```

On older versions of Claude Code: `/plugin marketplace add Stefan951-alt/professor-tafel`, then `/plugin install professor-tafel@professor-tafel`.

Then ask Claude, for example: "Turn this script into a lecture with the professor at the chalkboard" (attach the PDF) or "Explain Bayes' theorem like a professor at the board, in Spanish". Claude builds the page and gives you a link to the artifact or the HTML file. Any subject and any language work; German and English have complete button texts, other languages get translated ones from the AI.

**Controls:** space or yellow button: stop and ask (speak or type) · K: pause · arrow keys: step back and forward · F: fullscreen · C: subtitles. Chapters, timeline and speed work like a video player.

## What works where

| | In Claude (as an artifact) | In a browser (player or HTML file) |
|---|---|---|
| Lecture, board, subtitles, exercises | yes | yes |
| Voice | Claude voice | the browser's voices |
| Male or female professor | yes, set once per voice | yes, the figure follows the voice |
| Talking and asking questions | yes, by voice or typing | yes, with your own AI key |

## What data goes where

- **In Claude:** what you say or type goes to Claude together with the board content, through your Claude account. Dictation and voice also run through Claude.
- **In a browser with your own AI key:** your questions and the lecture content go straight from your browser to the provider you chose, not to this site. The provider's prices and privacy rules apply. The key stays in your browser: for this tab only, or on the device if you tick "Remember the key on this device". "Disconnect" deletes it.
- **In a browser without an AI:** nothing is sent except KaTeX and fonts (below). The voice comes from the browser or operating system; some browsers use their vendor's online voices. Dictation uses the browser's speech recognition; Chrome sends that audio to Google.
- **Progress and pasted lectures:** stay in the browser (localStorage).
- **Loaded from outside:** KaTeX for formulas (cdnjs.cloudflare.com) and fonts (Google Fonts). GitHub Pages serves the player.
- The build script runs locally and sends nothing.

## Build a lecture yourself

```
python3 plugins/professor-tafel/skills/professor-tafel/scripts/build.py my-lecture.json
```

The format is described in [`lecture-format.md`](plugins/professor-tafel/skills/professor-tafel/references/lecture-format.md). `python3 tools/build_docs.py` rebuilds the player for GitHub Pages.

## License

Copyright (c) 2026 Stefan951-alt. [PolyForm Strict 1.0.0](LICENSE): anyone may view and use Professor an der Tafel for noncommercial purposes. Copying, redistributing, modifying and selling are not allowed; commercial use (including by companies) only with written permission. Lecture pages you build may be shared unchanged for noncommercial purposes.
