# BioNexus AI Version 3

A low-memory, full-stack educational biotechnology platform built with FastAPI and plain JavaScript.

## Main features

- NCBI gene search
- UniProt protein search
- Disease knowledge cards
- Ensembl genome lookup
- RCSB PDB metadata and 3D structure viewer
- Europe PMC paper search and recommendation
- AI research assistant
- AI tutor
- Flashcard and quiz generators
- Educational CRISPR concept guide
- Mutation notation explainer
- Drug-target research explorer
- PDF paper summarizer
- Educational lab-protocol overviews
- Curated pathway explorer

## Local setup

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install and run:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

Full beginner instructions are in `GUIDE.md`.


## Version 3
Structured flashcards, quizzes and CRISPR educational cards; working NGL 2.4.0 viewer.
