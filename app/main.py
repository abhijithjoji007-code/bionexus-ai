from fastapi import FastAPI, Request, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from app.config import MAX_UPLOAD_BYTES
from app.data import PATHWAYS, PROTOCOLS
from app.schemas import (FLASHCARD_SCHEMA, QUIZ_SCHEMA, TUTOR_SCHEMA, CRISPR_SCHEMA,
                         MUTATION_SCHEMA, DISEASE_SCHEMA, RESEARCH_SCHEMA,
                         DRUG_TARGET_SCHEMA, PAPER_SUMMARY_SCHEMA)
from app.services.ncbi import search_gene
from app.services.uniprot import search_protein
from app.services.europepmc import search_papers
from app.services.ensembl import lookup_symbol
from app.services.rcsb import get_structure
from app.services.gemini import generate_structured
from app.services.pdf_reader import extract_pdf_text

app = FastAPI(title="BioNexus AI", version="4.0.0")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

class QueryBody(BaseModel):
    query: str = Field(min_length=2, max_length=1000)
class QuizBody(BaseModel):
    topic: str = Field(min_length=2, max_length=200)
    difficulty: str = Field(default="intermediate", max_length=30)
    count: int = Field(default=5, ge=3, le=10)
class MutationBody(BaseModel):
    mutation: str = Field(min_length=2, max_length=200)

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
async def health():
    import os
    return {"status": "ok", "version": "4.0.0", "ai_mode": os.getenv("AI_MODE", "auto")}

@app.get("/api/gene/{symbol}")
async def gene(symbol: str): return await search_gene(symbol)
@app.get("/api/protein/{query}")
async def protein(query: str): return await search_protein(query)
@app.get("/api/papers")
async def papers(q: str, size: int = 8): return await search_papers(q, size)
@app.get("/api/genome/{symbol}")
async def genome(symbol: str): return await lookup_symbol(symbol)
@app.get("/api/structure/{pdb_id}")
async def structure(pdb_id: str): return await get_structure(pdb_id)

@app.get("/api/disease/{query}")
async def disease(query: str):
    papers = await search_papers(f'TITLE_ABS:"{query}" AND (disease OR disorder)', 6)
    ai = await generate_structured(feature="disease", topic=query,
        prompt=f"Create a careful educational disease overview for '{query}'. Do not diagnose or recommend treatment.",
        schema=DISEASE_SCHEMA, max_output_tokens=1500)
    return {"ai": ai, "papers": papers["papers"]}

@app.post("/api/research-assistant")
async def research_assistant(body: QueryBody):
    papers = await search_papers(body.query, 5)
    context = "\n\n".join(f"TITLE: {p['title']}\nABSTRACT: {p['abstract'][:1800]}" for p in papers["papers"] if p.get("abstract"))
    ai = await generate_structured(feature="research", topic=body.query,
        prompt=f"QUESTION:\n{body.query}\n\nRETRIEVED ABSTRACTS:\n{context or 'No abstracts returned.'}\n\nAnswer from supplied evidence and established background.",
        schema=RESEARCH_SCHEMA, max_output_tokens=1900)
    return {"ai": ai, "papers": papers["papers"]}

@app.post("/api/tutor")
async def tutor(body: QueryBody):
    return await generate_structured(feature="tutor", topic=body.query,
        prompt=f"Teach '{body.query}' to a second-year biotechnology engineering student with overview, key terms, ordered sections, analogy, mistakes and self-check questions.",
        schema=TUTOR_SCHEMA, max_output_tokens=2200)

@app.post("/api/flashcards")
async def flashcards(body: QueryBody):
    return await generate_structured(feature="flashcards", topic=body.query,
        prompt=f"Generate 8 concise and accurate biotechnology flashcards about '{body.query}'.",
        schema=FLASHCARD_SCHEMA, max_output_tokens=1900)

@app.post("/api/quiz")
async def quiz(body: QuizBody):
    return await generate_structured(feature="quiz", topic=body.topic,
        prompt=f"Generate exactly {body.count} {body.difficulty} multiple-choice questions about '{body.topic}', each with four options, answer_index 0-3 and explanation.",
        schema=QUIZ_SCHEMA, max_output_tokens=2400)

@app.post("/api/crispr-guide")
async def crispr_guide(body: QueryBody):
    return await generate_structured(feature="crispr", topic=body.query,
        prompt=f"Create an educational CRISPR planning guide for '{body.query}' covering function, contexts, Cas concepts, PAMs, targeting, off-targets, controls, validation, ethics and trusted resources. Do not output sequences or operational parameters.",
        schema=CRISPR_SCHEMA, max_output_tokens=2100)

@app.post("/api/mutation")
async def mutation(body: MutationBody):
    return await generate_structured(feature="mutation", topic=body.mutation,
        prompt=f"Explain mutation notation '{body.mutation}' educationally: components, consequence categories, evidence and limitations. Do not diagnose.",
        schema=MUTATION_SCHEMA, max_output_tokens=1500)

@app.post("/api/drug-targets")
async def drug_targets(body: QueryBody):
    papers = await search_papers(f'"{body.query}" AND (drug target OR therapeutic target)', 6)
    titles = "\n".join(f"- {p['title']}" for p in papers["papers"])
    ai = await generate_structured(feature="drug_targets", topic=body.query,
        prompt=f"Create an educational drug-target landscape for '{body.query}'. Separate established classes from investigational hypotheses and state evidence status. Avoid treatment advice.\n{titles}",
        schema=DRUG_TARGET_SCHEMA, max_output_tokens=2100)
    return {"ai": ai, "papers": papers["papers"]}

@app.get("/api/protocol/{protocol_id}")
async def protocol(protocol_id: str):
    item = PROTOCOLS.get(protocol_id.lower())
    if not item: return {"found": False, "available": list(PROTOCOLS)}
    return {"found": True, **item, "notice": "Educational overview only. Use approved institutional SOPs and trained supervision."}

@app.get("/api/pathway/{pathway_id}")
async def pathway(pathway_id: str):
    item = PATHWAYS.get(pathway_id.lower())
    if not item: return {"found": False, "available": list(PATHWAYS)}
    return {"found": True, **item}

@app.post("/api/summarize-pdf")
async def summarize_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf": raise HTTPException(400, "Upload a PDF file.")
    raw = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(raw) > MAX_UPLOAD_BYTES: raise HTTPException(413, "PDF exceeds the 5 MB limit.")
    try: text = extract_pdf_text(raw)
    except Exception as exc: raise HTTPException(400, f"Could not read PDF: {exc}")
    if len(text.strip()) < 200: raise HTTPException(400, "The PDF has too little extractable text. Scanned PDFs are unsupported.")
    return await generate_structured(feature="pdf", topic=file.filename or "uploaded paper",
        prompt=f"Summarize only this supplied paper text into research question, methods, findings, limitations, implications and key terms.\n\n{text}",
        schema=PAPER_SUMMARY_SCHEMA, max_output_tokens=2400)
