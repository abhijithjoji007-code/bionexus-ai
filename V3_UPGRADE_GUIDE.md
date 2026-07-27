# BioNexus AI Version 3 — Complete Stable Project

This folder is a complete project, not a partial patch. It includes the polished Version 2 interface plus Version 3 stability fixes.

## What Version 3 fixes

- Flashcards use Gemini structured JSON and render as flip cards.
- Quizzes use structured JSON, scoring and explanations.
- CRISPR results use separate educational sections rather than one short paragraph.
- The NGL 2.4.0 viewer and `rcsb://` loader are included.
- RCSB experimental-method formatting is corrected.
- No local AI model, React server, vector database or large biological dataset is added.

## Replace your project safely

1. Stop Uvicorn with `Ctrl+C`.
2. In your old project, verify `.env` is ignored:

```powershell
git init
git check-ignore .env
```

It must print `.env`.

3. Save the old working state:

```powershell
git add .
git commit -m "Save Version 2 before Version 3"
```

4. Keep a private copy of the old `.env` file. Do not upload or share it.
5. Extract this Version 3 ZIP.
6. Create a new `.env` inside the extracted folder:

```powershell
Copy-Item .env.example .env
```

7. Copy your existing values from the old `.env` into the new `.env`.

## Install and run

Open the extracted `bionexus-ai-v3` folder in VS Code, then:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m py_compile app\main.py app\services\gemini.py
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000` and hard-refresh with `Ctrl+F5`.

## Required NGL line

`app/templates/index.html` already contains:

```html
<script defer src="https://cdn.jsdelivr.net/npm/ngl@2.4.0/dist/ngl.js"></script>
```

Do not change it back to the old development build.

## Test checklist

Database tools:

```text
BRCA1
hemoglobin
TP53
synthetic biology
4HHB
```

AI tools:

```text
Flashcards: microbiology
Quiz: biochemistry
CRISPR: TP53
Tutor: glycolysis
Mutation: BRCA1 c.68_69del
```

## CRISPR safety scope

The feature explains gene function, Cas/PAM concepts, targeting and off-target reasoning, controls, validation categories, ethics and trusted resources. It intentionally does not generate guide sequences, target exons, cloning steps, delivery settings or optimization parameters.

## After all tests pass

```powershell
git init
git check-ignore .env
git add .
git commit -m "Build BioNexus AI Version 3"
git branch -M main
```

Then create an empty GitHub repository and push. Deploy to Render only after GitHub and local testing are complete.
