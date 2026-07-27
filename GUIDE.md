# Complete Beginner Guide — AI Biotech Knowledge Hub

## 1. What you are building

This project is one lightweight FastAPI application. FastAPI serves:

1. The website frontend.
2. Your Python API.
3. Requests to NCBI, UniProt, Europe PMC, Ensembl and RCSB PDB.
4. Optional Gemini-powered learning features.

No local AI model is downloaded. No Node.js server, React build, Docker, PostgreSQL or vector database is required for version 1.

## 2. Why this architecture is suited to free tiers

- One Python process and one deployment.
- `--workers 1` prevents duplicate memory use.
- Plain HTML/CSS/JavaScript avoids a large Node build.
- External scientific databases are queried only when needed.
- A small in-memory TTL cache is capped at about 200 entries.
- PDF upload is limited to 5 MB and 15 pages.
- The project does not store uploaded files.
- AI is optional and runs through an API, not in server RAM.

Expected idle memory is normally much lower than an app that loads Transformers, PyTorch, Chroma or a local embedding model. Exact memory depends on the host and traffic.

## 3. Install these free applications

1. Python 3.12.
2. Visual Studio Code.
3. Git.
4. A GitHub account.
5. A Render account.
6. Optional: Google AI Studio account for a Gemini API key.

During Python installation on Windows, select **Add Python to PATH**.

## 4. Project folder tree

Every supplied file is already in this exact structure:

```text
ai-biotech-knowledge-hub/
├── app/
│   ├── __init__.py
│   ├── cache.py
│   ├── config.py
│   ├── data.py
│   ├── main.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ensembl.py
│   │   ├── europepmc.py
│   │   ├── gemini.py
│   │   ├── http.py
│   │   ├── ncbi.py
│   │   ├── pdf_reader.py
│   │   ├── rcsb.py
│   │   └── uniprot.py
│   ├── static/
│   │   ├── app.js
│   │   └── styles.css
│   └── templates/
│       └── index.html
├── .env.example
├── .gitignore
├── GUIDE.md
├── README.md
├── render.yaml
└── requirements.txt
```

Do not paste Python code into the terminal. Code goes inside the listed files. Commands go inside the VS Code terminal.

## 5. Open the project correctly

1. Extract the ZIP.
2. Open VS Code.
3. Click **File → Open Folder**.
4. Select the extracted `ai-biotech-knowledge-hub` folder.
5. Confirm that `requirements.txt` is visible at the top level.

The terminal must point to the project root. It should end with something similar to:

```text
...\ai-biotech-knowledge-hub>
```

Check using:

```powershell
pwd
```

or Command Prompt:

```cmd
cd
```

## 6. Create the virtual environment

In the VS Code terminal, run:

```powershell
python -m venv .venv
```

PowerShell activation:

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this only for the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

Command Prompt activation:

```cmd
.venv\Scripts\activate.bat
```

After activation, `(.venv)` should appear before the terminal path.

Select the same interpreter in VS Code:

1. Press `Ctrl+Shift+P`.
2. Search **Python: Select Interpreter**.
3. Choose the interpreter inside `.venv`.

## 7. Install dependencies

Run from the project root:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Verify:

```powershell
python -c "import fastapi, httpx, jinja2, pypdf; print('Dependencies OK')"
```

## 8. Create your environment file

Do not rename `.env.example` by editing only its display name when file extensions are hidden.

PowerShell:

```powershell
Copy-Item .env.example .env
```

Command Prompt:

```cmd
copy .env.example .env
```

Open the new `.env` file.

Minimum version, without AI:

```env
GEMINI_API_KEY=
GEMINI_MODEL=gemini-3-flash-preview
NCBI_EMAIL=your-real-email@example.com
NCBI_TOOL=ai-biotech-knowledge-hub
```

Database search, genome lookup, paper search and protein visualization work without Gemini.

## 9. Optional Gemini free-tier setup

1. Open Google AI Studio.
2. Create an API key.
3. Restrict it to the Gemini API where available.
4. Paste it only into `.env`:

```env
GEMINI_API_KEY=your_actual_key
```

Never write the key in `app.js`, `index.html`, GitHub, screenshots or README.

Free-tier models and quotas change. If the configured model returns a model-not-found or quota error, inspect the currently available free-tier models in your AI Studio account and update `GEMINI_MODEL`.

## 10. Start the application

Run this from the folder containing `requirements.txt`:

```powershell
uvicorn app.main:app --reload
```

Do not run `python app/main.py`; this project is started with Uvicorn.

Open:

- Website: `http://127.0.0.1:8000`
- Automatic API testing page: `http://127.0.0.1:8000/docs`
- Health check: `http://127.0.0.1:8000/health`

Stop the server with `Ctrl+C`.

## 11. Feature-to-file map

### Website layout

Paste or edit HTML in:

```text
app/templates/index.html
```

### Website design

Paste or edit CSS in:

```text
app/static/styles.css
```

### Browser buttons and API calls

Paste or edit JavaScript in:

```text
app/static/app.js
```

### All API routes

Paste or edit route code in:

```text
app/main.py
```

### NCBI gene search

```text
app/services/ncbi.py
```

### UniProt protein search

```text
app/services/uniprot.py
```

### Europe PMC papers

```text
app/services/europepmc.py
```

### Ensembl genome lookup

```text
app/services/ensembl.py
```

### RCSB PDB metadata

```text
app/services/rcsb.py
```

### Gemini AI calls and safety system prompt

```text
app/services/gemini.py
```

### PDF text extraction limits

```text
app/services/pdf_reader.py
app/config.py
```

### Curated protocols and pathways

```text
app/data.py
```

### Python packages

```text
requirements.txt
```

### Deployment configuration

```text
render.yaml
```

## 12. How each feature works

### Gene search

The browser calls `/api/gene/{symbol}`. `app/main.py` sends it to `search_gene()` in `app/services/ncbi.py`, which first searches NCBI Gene and then requests a summary.

### Protein search

`/api/protein/{query}` requests one human protein from UniProt and returns accession, names, sequence, function and cellular-location information.

### Disease explorer

The app fetches related Europe PMC papers and, when Gemini is enabled, creates an educational overview. It is deliberately not a diagnostic tool.

### Genome browser

The first version performs an Ensembl symbol lookup and displays coordinates and transcript records. It also returns an Ensembl source link. This is more reliable on a free server than downloading genomic datasets.

### Protein viewer

The server validates the PDB ID and retrieves metadata from RCSB. The browser then loads the public mmCIF structure directly into NGL. The large structure file does not pass through or remain in your Render server memory.

### Research assistant

The app fetches up to five publication abstracts, then supplies limited context to Gemini. This is a small retrieval-augmented generation workflow without a vector database.

### Flashcards, tutor and quiz

These call Gemini only when requested. They do not keep a model in memory.

### Lab protocols

These are educational overviews containing purpose, stages, controls, safety and troubleshooting categories. They intentionally do not replace supervised institutional SOPs.

### CRISPR guide

The feature teaches target-selection concepts, PAMs, controls, off-target reasoning and ethics. It intentionally does not generate actionable guide sequences or experimental parameters.

### PDF summarizer

It accepts text-based PDFs only, limits files to 5 MB, reads at most 15 pages, and sends a capped amount of extracted text to Gemini. Scanned-image PDFs are not OCR-processed to keep memory and dependency usage low.

## 13. Test features before GitHub

Use these examples:

- Gene: `BRCA1`
- Protein: `hemoglobin`
- Disease: `Alzheimer's disease`
- Genome: `TP53`
- Papers: `synthetic biology`
- PDB: `4HHB`
- Pathway: Glycolysis
- Protocol: PCR

Test `/docs` too. A feature should return JSON rather than an HTML server error.

## 14. Common errors from the earlier project

### “Could not import module app.main”

You are likely in the wrong folder. Run:

```powershell
dir
```

You must see both `app` and `requirements.txt`, then run:

```powershell
uvicorn app.main:app --reload
```

### `ModuleNotFoundError`

Activate `.venv`, select its VS Code interpreter, and run:

```powershell
pip install -r requirements.txt
```

### Terminal does not accept typing

Click once inside the terminal. If a server is currently running, press `Ctrl+C`. Create a new terminal with **Terminal → New Terminal** when necessary.

### Port 8000 is occupied

Run:

```powershell
uvicorn app.main:app --reload --port 8001
```

Then open `http://127.0.0.1:8001`.

### PowerShell execution policy error

Use:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate again.

### Gemini 400, 404 or model-not-found

The model name may no longer be available. Change `GEMINI_MODEL` in `.env` to a free-tier model shown in your AI Studio account, stop Uvicorn and restart it.

### Gemini 429

The free quota or rate limit was reached. Database features still work. Wait for the provider's quota reset or reduce repeated calls; do not add billing unless you independently choose to.

### NCBI/UniProt/Europe PMC timeout

Try again later. These are external services. The app has a 20-second timeout so a free server does not hang indefinitely.

### PDF has too little text

It may be scanned. Use a text-based paper PDF or paste the abstract into Research Assistant. OCR was intentionally excluded to keep deployment small.

### CSS or JavaScript changes do not appear

Hard-refresh with `Ctrl+F5`. Confirm the file was edited under `app/static`, not in another copied folder.

## 15. GitHub push — exact commands

Before Git, verify `.env` is ignored:

```powershell
git check-ignore .env
```

It should print `.env`.

Initialize and commit:

```powershell
git init
git add .
git status
git commit -m "Build AI Biotech Knowledge Hub"
git branch -M main
```

On GitHub:

1. Click **New repository**.
2. Name it `ai-biotech-knowledge-hub`.
3. Keep it public for your portfolio.
4. Do not initialize it with a README, `.gitignore`, or license because those files already exist.
5. Create the repository.
6. Copy its HTTPS URL.

Then run, replacing `YOUR_USERNAME`:

```powershell
git remote add origin https://github.com/YOUR_USERNAME/ai-biotech-knowledge-hub.git
git push -u origin main
```

If `origin already exists`:

```powershell
git remote -v
git remote set-url origin https://github.com/YOUR_USERNAME/ai-biotech-knowledge-hub.git
git push -u origin main
```

For later updates:

```powershell
git add .
git commit -m "Improve biotech hub"
git push
```

Never use `git add .` until you have confirmed `.env` is ignored.

## 16. Deploy free on Render

This repository includes `render.yaml`, but the dashboard route is easiest for a first deployment.

1. Sign in to Render using GitHub.
2. Click **New → Web Service**.
3. Connect `ai-biotech-knowledge-hub`.
4. Configure:
   - Runtime: Python
   - Branch: `main`
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT --workers 1`
   - Instance type: Free
5. Add environment variables:
   - `GEMINI_API_KEY`: your key, optional
   - `GEMINI_MODEL`: the free-tier model currently available to you
   - `NCBI_EMAIL`: your email
   - `NCBI_TOOL`: `ai-biotech-knowledge-hub`
6. Deploy.

Do not upload `.env` to Render. Dashboard environment variables replace it.

The free web service can sleep when unused, so its first request after inactivity may be slower. It is appropriate for a portfolio demo, not guaranteed production availability.

After deployment, test:

```text
https://YOUR-SERVICE.onrender.com/health
```

Then open the homepage and test one database feature and one AI feature.

## 17. Automatic deployment after GitHub pushes

When Render auto-deploy is enabled, this workflow updates the website:

```powershell
git add .
git commit -m "Describe the change"
git push
```

Render detects the new commit, rebuilds, and deploys it. Read the Render logs if deployment fails.

## 18. Free-tier and memory rules

Keep these constraints unless you later move to a paid server:

1. Keep `--workers 1`.
2. Do not install TensorFlow, PyTorch, Transformers, sentence-transformers or Chroma.
3. Do not download NCBI, UniProt or PDB datasets into the repository.
4. Keep PDF limits.
5. Keep result page sizes under 20.
6. Do not store user-uploaded files.
7. Avoid SQLite writes on ephemeral deployment storage for important data.
8. Do not add multiple background workers.
9. Use browser-side structure rendering as this project does.
10. Keep secrets only in `.env` and Render environment variables.

## 19. Resume description

**AI Biotech Knowledge Hub — FastAPI, JavaScript, Bioinformatics APIs, Generative AI**

Built and deployed a low-memory biotechnology learning and research platform integrating NCBI Gene, UniProt, Ensembl, RCSB PDB and Europe PMC. Implemented gene/protein/genome exploration, browser-side 3D protein visualization, publication retrieval, PDF summarization, and AI-powered tutoring, quizzes and flashcards. Added API caching, upload limits, environment-based secret management and free-tier deployment through GitHub and Render.

## 20. Strong portfolio improvements after version 1

Build these one at a time rather than all at once:

1. Better result cards instead of raw JSON.
2. User bookmarks stored in browser `localStorage`.
3. Search history stored locally, not on the server.
4. JSON parsing into interactive flashcards and quiz scoring.
5. Unit tests with mocked external API responses.
6. GitHub Actions that run tests on each push.
7. A source-citation panel for AI answers.
8. Accessibility and mobile testing.
9. A demo video and architecture diagram.
10. A clear README with screenshots and limitations.

Finish and deploy version 1 before adding these upgrades.
