"use strict";

const results = document.getElementById("results");
const resultsTitle = document.getElementById("resultsTitle");
const statusBox = document.getElementById("statusBox");
const clearResults = document.getElementById("clearResults");
const fileInput = document.getElementById("pdfInput");
let nglStage = null;
let quizState = null;

const esc = (v = "") => String(v)
  .replaceAll("&", "&amp;").replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;").replaceAll('"', "&quot;")
  .replaceAll("'", "&#039;");
const val = (id) => document.getElementById(id)?.value.trim() || "";
const fmt = (v) => (v === null || v === undefined || v === "") ? "Not available" : new Intl.NumberFormat("en-US").format(v);

function setStatus(message, type = "info") {
  statusBox.textContent = message;
  statusBox.className = `status-box ${type}`;
  statusBox.classList.remove("hidden");
}
function clearStatus() { statusBox.classList.add("hidden"); statusBox.textContent = ""; }
function setLoading(title) {
  resultsTitle.textContent = title;
  clearResults.classList.remove("hidden");
  results.className = "results-container";
  results.innerHTML = `<div class="loading-skeleton"><div class="skeleton"></div><div class="skeleton"></div><div class="skeleton"></div></div>`;
  setStatus("Retrieving and processing data…");
  document.getElementById("resultsSection").scrollIntoView({ behavior: "smooth", block: "start" });
}
function showError(message) {
  resultsTitle.textContent = "Request could not be completed";
  results.className = "results-container empty-state";
  results.innerHTML = `<div class="empty-illustration">!</div><h3>Something went wrong</h3><p>${esc(message)}</p>`;
  setStatus(message, "error");
}
function resetResults() {
  quizState = null;
  if (nglStage) { nglStage.dispose(); nglStage = null; }
  resultsTitle.textContent = "Your results will appear here";
  results.className = "results-container empty-state";
  results.innerHTML = `<div class="empty-illustration">⌁</div><h3>Choose a tool to begin</h3><p>Every AI tool uses the same structured response format.</p>`;
  clearStatus(); clearResults.classList.add("hidden");
}
async function apiRequest(url, options = {}) {
  try {
    const response = await fetch(url, options);
    const contentType = response.headers.get("content-type") || "";
    const data = contentType.includes("application/json") ? await response.json() : { detail: await response.text() };
    if (!response.ok) throw new Error(data.detail || `Request failed with status ${response.status}.`);
    clearStatus(); return data;
  } catch (error) { showError(error.message || "Unknown request error."); return null; }
}
function unwrapAI(payload) {
  if (!payload) throw new Error("The AI service returned no response.");
  if (payload.ok !== true) throw new Error(payload.error || "The AI request failed.");
  if (!payload.data) throw new Error("Structured AI data was not returned.");
  if (payload.mode === "mock") setStatus(payload.notice || "Demo data is being shown.", "mock");
  return payload.data;
}
function sectionCard(title, content) { return `<article class="result-card"><h3>${esc(title)}</h3>${content}</article>`; }
function bulletList(items = []) { return Array.isArray(items) && items.length ? `<ul>${items.map(x => `<li>${esc(x)}</li>`).join("")}</ul>` : "<p>None returned.</p>"; }
function chips(items = []) { return Array.isArray(items) && items.length ? `<div class="chip-row">${items.map(x => `<span class="chip">${esc(x)}</span>`).join("")}</div>` : "<p>None returned.</p>"; }
function dataItem(label, value) { return `<div class="data-item"><small>${esc(label)}</small><strong>${esc(value ?? "Not available")}</strong></div>`; }
function externalLink(url, label = "Open original source") { return url ? `<a class="source-link" href="${esc(url)}" target="_blank" rel="noopener">${esc(label)} ↗</a>` : ""; }
function renderPapers(papers = [], heading = "Related publications") {
  const cards = papers.map(p => `<article class="paper-card"><h3>${esc(p.title || "Untitled publication")}</h3><div class="paper-meta">${esc(p.authors || "Unknown authors")}${p.journal ? ` · ${esc(p.journal)}` : ""}${p.year ? ` · ${esc(p.year)}` : ""}</div><div class="chip-row"><span class="chip">${fmt(p.cited_by)} citations</span>${p.is_open_access ? '<span class="chip">Open access</span>' : ""}</div>${p.abstract ? `<p class="abstract">${esc(p.abstract)}</p>` : "<p>Abstract not available.</p>"}${externalLink(p.url, "Read publication")}</article>`).join("");
  return sectionCard(heading, cards ? `<div class="paper-grid">${cards}</div>` : "<p>No publications were returned.</p>");
}

async function runGeneSearch() {
  const q = val("geneInput"); if (!q) return showError("Enter a gene symbol such as BRCA1.");
  setLoading(`Searching for ${q}`); const d = await apiRequest(`/api/gene/${encodeURIComponent(q)}`); if (!d) return; if (!d.found) return showError(d.message || "Gene not found.");
  resultsTitle.textContent = `${d.symbol} gene`; results.className = "results-container result-stack";
  results.innerHTML = sectionCard(`${d.symbol} — ${d.full_name}`, `<p>${esc(d.summary)}</p><div class="data-grid">${dataItem("NCBI Gene ID", d.gene_id)}${dataItem("Organism", d.organism)}${dataItem("Chromosome", d.chromosome)}${dataItem("Map location", d.map_location)}${dataItem("Aliases", d.aliases || "None")}${dataItem("Coordinates", d.start !== null && d.stop !== null ? `${fmt(d.start)} – ${fmt(d.stop)}` : "Not available")}</div>${externalLink(d.source_url, "View in NCBI")}`);
}
async function runProteinSearch() {
  const q = val("proteinInput"); if (!q) return showError("Enter a protein or gene name.");
  setLoading(`Searching UniProt for ${q}`); const d = await apiRequest(`/api/protein/${encodeURIComponent(q)}`); if (!d) return; if (!d.found) return showError(d.message || "Protein not found.");
  resultsTitle.textContent = d.name; results.className = "results-container result-stack";
  results.innerHTML = sectionCard(d.name, `<p>${esc(d.function)}</p><div class="data-grid">${dataItem("Accession", d.accession)}${dataItem("Genes", (d.genes || []).join(", ") || "Not available")}${dataItem("Length", d.length ? `${fmt(d.length)} amino acids` : "Not available")}${dataItem("Molecular mass", d.mass ? `${fmt(d.mass)} Da` : "Not available")}${dataItem("Organism", d.organism)}${dataItem("Locations", (d.locations || []).join(", ") || "Not returned")}</div><h4>Protein sequence</h4><div class="sequence">${esc(d.sequence || "Not returned")}</div>${externalLink(d.source_url, "View in UniProt")}`);
}
async function runDiseaseSearch() {
  const q = val("diseaseInput"); if (!q) return showError("Enter a disease name.");
  setLoading(`Building disease overview for ${q}`); const p = await apiRequest(`/api/disease/${encodeURIComponent(q)}`); if (!p) return;
  try { const d = unwrapAI(p.ai); resultsTitle.textContent = d.name || q; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Definition", `<p>${esc(d.definition)}</p>`) + sectionCard("Biological basis", `<p>${esc(d.biological_basis)}</p>`) + sectionCard("Established risk factors", bulletList(d.established_risk_factors)) + sectionCard("Genes or biomarkers", bulletList(d.associated_genes_or_biomarkers)) + sectionCard("Research directions", bulletList(d.research_directions)) + sectionCard("Limitations", bulletList(d.limitations)) + renderPapers(p.papers || []); } catch (e) { showError(e.message); }
}
async function runGenomeSearch() {
  const q = val("genomeInput"); if (!q) return showError("Enter a gene symbol such as TP53.");
  setLoading(`Retrieving genomic record for ${q}`); const d = await apiRequest(`/api/genome/${encodeURIComponent(q)}`); if (!d) return; if (!d.found) return showError(d.message || "Genome record not found.");
  const rows = (d.transcripts || []).map(t => `<tr><td>${esc(t.id)}</td><td>${fmt(t.start)}</td><td>${fmt(t.end)}</td><td>${t.strand === 1 ? "+" : "−"}</td><td>${esc(t.biotype || "")}</td></tr>`).join("");
  resultsTitle.textContent = `${d.display_name} genomic record`; results.className = "results-container result-stack";
  results.innerHTML = sectionCard(d.display_name, `<p>${esc(d.description || "No description returned.")}</p><div class="data-grid">${dataItem("Region", d.seq_region_name)}${dataItem("Start", fmt(d.start))}${dataItem("End", fmt(d.end))}${dataItem("Strand", d.strand === 1 ? "Forward (+)" : "Reverse (−)")}${dataItem("Biotype", d.biotype)}${dataItem("Species", d.species)}</div>${rows ? `<h4>Transcripts</h4><div style="overflow:auto"><table class="transcript-table"><thead><tr><th>ID</th><th>Start</th><th>End</th><th>Strand</th><th>Biotype</th></tr></thead><tbody>${rows}</tbody></table></div>` : ""}${externalLink(d.source_url, "Open Ensembl")}`);
}
async function runPaperSearch() {
  const q = val("paperInput"); if (!q) return showError("Enter a research topic.");
  setLoading(`Searching publications for ${q}`); const d = await apiRequest(`/api/papers?q=${encodeURIComponent(q)}&size=8`); if (!d) return;
  resultsTitle.textContent = `Papers about ${q}`; results.className = "results-container result-stack"; results.innerHTML = renderPapers(d.papers || [], `${fmt(d.count)} matches — top publications`);
}
async function runStructureSearch() {
  const q = val("pdbInput").toUpperCase(); if (!q) return showError("Enter a PDB ID such as 4HHB.");
  setLoading(`Loading PDB structure ${q}`); const d = await apiRequest(`/api/structure/${encodeURIComponent(q)}`); if (!d) return; if (!d.found) return showError(d.message || "Structure not found.");
  resultsTitle.textContent = `3D structure ${d.pdb_id}`; results.className = "results-container";
  results.innerHTML = `<div class="structure-layout">${sectionCard(d.title || "Protein structure", `<div class="data-grid">${dataItem("PDB ID", d.pdb_id)}${dataItem("Method", d.method)}${dataItem("Resolution", d.resolution ? `${d.resolution} Å` : "Not available")}${dataItem("Polymer entities", fmt(d.polymer_entity_count))}${dataItem("Deposited atoms", fmt(d.deposited_atom_count))}</div>${d.citation_title ? `<h4>Primary citation</h4><p>${esc(d.citation_title)}</p>` : ""}${externalLink(d.source_url, "Open in RCSB PDB")}`)}<div id="proteinViewport"></div></div>`;
  if (typeof NGL === "undefined") return setStatus("The NGL viewer did not load.", "error");
  if (nglStage) nglStage.dispose(); nglStage = new NGL.Stage("proteinViewport", { backgroundColor: "white" });
  try { const c = await nglStage.loadFile(`rcsb://${d.pdb_id.toLowerCase()}`); c.addRepresentation("cartoon", { colorScheme: "chainname" }); c.addRepresentation("ball+stick", { sele: "hetero and not water" }); c.autoView(); } catch (e) { setStatus(`3D display failed: ${e?.message || String(e)}`, "error"); }
}

async function runResearchAssistant() {
  const q = val("researchInput"); if (!q) return showError("Enter a focused biotechnology research question.");
  setLoading("Retrieving literature and preparing response"); const p = await apiRequest("/api/research-assistant", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ query: q }) }); if (!p) return;
  try { const d = unwrapAI(p.ai); resultsTitle.textContent = "Research assistant response"; results.className = "results-container result-stack"; results.innerHTML = sectionCard(q, `<p>${esc(d.answer)}</p>`) + sectionCard("Key findings", bulletList(d.key_findings)) + sectionCard("Uncertainties", bulletList(d.uncertainties)) + sectionCard("Source titles used", bulletList(d.source_titles_used)) + renderPapers(p.papers || []); } catch (e) { showError(e.message); }
}
async function runTutor() {
  const q = val("tutorInput"); if (!q) return showError("Enter a tutor topic.");
  setLoading(`Preparing a lesson about ${q}`); const p = await apiRequest("/api/tutor", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ query: q }) }); if (!p) return;
  try { const d = unwrapAI(p); resultsTitle.textContent = d.title; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Overview", `<p>${esc(d.overview)}</p>`) + sectionCard("Key terms", `<div class="data-grid">${(d.key_terms || []).map(x => dataItem(x.term, x.definition)).join("")}</div>`) + (d.sections || []).map(x => sectionCard(x.heading, `<p>${esc(x.content)}</p>`)).join("") + sectionCard("Analogy", `<p>${esc(d.analogy)}</p>`) + sectionCard("Common mistakes", bulletList(d.common_mistakes)) + sectionCard("Self-check questions", bulletList(d.self_check)); } catch (e) { showError(e.message); }
}
async function runFlashcards() {
  const q = val("flashInput"); if (!q) return showError("Enter a flashcard topic.");
  setLoading(`Generating flashcards about ${q}`); const p = await apiRequest("/api/flashcards", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ query: q }) }); if (!p) return;
  try { const d = unwrapAI(p); resultsTitle.textContent = d.title; results.className = "results-container"; results.innerHTML = `<div class="flashcard-grid">${d.cards.map((x, i) => `<article class="flashcard" tabindex="0"><div class="flashcard-inner"><div class="flashcard-face"><small>QUESTION ${i + 1}</small><h3>${esc(x.question)}</h3><p>Click to reveal</p></div><div class="flashcard-face flashcard-back"><small>ANSWER</small><p>${esc(x.answer)}</p></div></div></article>`).join("")}</div>`; results.querySelectorAll(".flashcard").forEach(c => { const flip = () => c.classList.toggle("flipped"); c.addEventListener("click", flip); c.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); flip(); } }); }); } catch (e) { showError(e.message); }
}
async function runQuiz() {
  const q = val("quizInput"); if (!q) return showError("Enter a quiz topic.");
  setLoading(`Generating a quiz about ${q}`); const p = await apiRequest("/api/quiz", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ topic: q, difficulty: "intermediate", count: 5 }) }); if (!p) return;
  try { const d = unwrapAI(p); quizState = { ...d, answered: new Set(), score: 0 }; renderQuiz(); } catch (e) { showError(e.message); }
}
function renderQuiz() {
  resultsTitle.textContent = quizState.title; results.className = "results-container";
  results.innerHTML = `<div id="quizScore" class="quiz-score">Score: <strong>0</strong> / ${quizState.questions.length}</div>${quizState.questions.map((q, qi) => `<article class="result-card" data-question="${qi}"><h3>${esc(q.question)}</h3>${q.options.map((o, oi) => `<button class="quiz-option" data-qi="${qi}" data-oi="${oi}">${String.fromCharCode(65 + oi)}. ${esc(o)}</button>`).join("")}<div class="quiz-explanation hidden"></div></article>`).join("")}`;
  results.querySelectorAll(".quiz-option").forEach(b => b.addEventListener("click", handleQuizAnswer));
}
function handleQuizAnswer(e) {
  const qi = Number(e.currentTarget.dataset.qi), oi = Number(e.currentTarget.dataset.oi); if (quizState.answered.has(qi)) return; quizState.answered.add(qi);
  const q = quizState.questions[qi], cardEl = results.querySelector(`[data-question="${qi}"]`); cardEl.querySelectorAll(".quiz-option").forEach((b, i) => { b.disabled = true; if (i === q.answer_index) b.classList.add("correct"); if (i === oi && oi !== q.answer_index) b.classList.add("incorrect"); }); if (oi === q.answer_index) quizState.score++;
  const ex = cardEl.querySelector(".quiz-explanation"); ex.textContent = q.explanation; ex.classList.remove("hidden"); document.getElementById("quizScore").innerHTML = `Score: <strong>${quizState.score}</strong> / ${quizState.questions.length}`;
}
async function runCrispr() {
  const q = val("crisprInput"); if (!q) return showError("Enter a gene name.");
  setLoading(`Preparing a CRISPR guide for ${q}`); const p = await apiRequest("/api/crispr-guide", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ query: q }) }); if (!p) return;
  try { const d = unwrapAI(p); resultsTitle.textContent = `${d.gene} CRISPR learning guide`; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Overview", `<p>${esc(d.overview)}</p>`) + sectionCard("Gene function", `<p>${esc(d.gene_function)}</p>`) + sectionCard("Research contexts", bulletList(d.research_contexts)) + sectionCard("Cas-system concepts", bulletList(d.cas_system_concepts)) + sectionCard("PAM concept", `<p>${esc(d.pam_concept)}</p>`) + sectionCard("Targeting considerations", bulletList(d.targeting_considerations)) + sectionCard("Off-target considerations", bulletList(d.off_target_considerations)) + sectionCard("Essential controls", bulletList(d.essential_controls)) + sectionCard("Validation categories", bulletList(d.validation_categories)) + sectionCard("Ethics and safety", bulletList(d.ethical_and_safety_notes)) + sectionCard("Trusted resources", bulletList(d.trusted_resources)); } catch (e) { showError(e.message); }
}
async function runMutation() {
  const q = val("mutationInput"); if (!q) return showError("Enter a mutation notation.");
  setLoading("Explaining mutation notation"); const p = await apiRequest("/api/mutation", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ mutation: q }) }); if (!p) return;
  try { const d = unwrapAI(p); resultsTitle.textContent = `Mutation: ${d.notation}`; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Plain-language interpretation", `<p>${esc(d.plain_language_interpretation)}</p>`) + sectionCard("Notation components", bulletList(d.notation_components)) + sectionCard("Possible consequence categories", bulletList(d.possible_consequence_categories)) + sectionCard("Evidence needed", bulletList(d.evidence_needed)) + sectionCard("Limitations", bulletList(d.limitations)); } catch (e) { showError(e.message); }
}
async function runDrugTargets() {
  const q = val("drugInput"); if (!q) return showError("Enter a disease or pathway.");
  setLoading(`Exploring target classes for ${q}`); const p = await apiRequest("/api/drug-targets", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ query: q }) }); if (!p) return;
  try { const d = unwrapAI(p.ai); const established = (d.established_target_classes || []).map(x => dataItem(`${x.name} — ${x.evidence_status}`, `${x.class}: ${x.mechanism_summary}`)).join(""); const investigational = (d.investigational_target_classes || []).map(x => dataItem(`${x.name} — ${x.evidence_status}`, x.rationale)).join(""); resultsTitle.textContent = `${d.topic} target landscape`; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Overview", `<p>${esc(d.overview)}</p>`) + sectionCard("Established target classes", `<div class="data-grid">${established}</div>`) + sectionCard("Investigational target classes", `<div class="data-grid">${investigational}</div>`) + sectionCard("Caveats", bulletList(d.caveats)) + renderPapers(p.papers || []); } catch (e) { showError(e.message); }
}
async function runProtocol() {
  const q = val("protocolInput"); setLoading("Loading protocol overview"); const d = await apiRequest(`/api/protocol/${encodeURIComponent(q)}`); if (!d) return; if (!d.found) return showError("Protocol not found.");
  resultsTitle.textContent = d.name; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Purpose", `<p>${esc(d.purpose)}</p>`) + sectionCard("Stages", bulletList(d.stages)) + sectionCard("Controls", bulletList(d.controls)) + sectionCard("Safety", bulletList(d.safety)) + sectionCard("Troubleshooting", chips(d.troubleshooting)) + sectionCard("Notice", `<p>${esc(d.notice)}</p>`);
}
async function runPathway() {
  const q = val("pathwayInput"); setLoading("Loading pathway overview"); const d = await apiRequest(`/api/pathway/${encodeURIComponent(q)}`); if (!d) return; if (!d.found) return showError("Pathway not found.");
  resultsTitle.textContent = d.name; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Overview", `<div class="chip-row"><span class="chip">${esc(d.location)}</span></div><p>${esc(d.purpose)}</p>`) + sectionCard("Major stages", `<ol>${d.steps.map(x => `<li>${esc(x)}</li>`).join("")}</ol>`) + sectionCard("Key enzymes and proteins", chips(d.key_enzymes));
}
async function runPdfSummary() {
  const f = fileInput.files[0]; if (!f) return showError("Choose a PDF before requesting a summary."); if (f.size > 5 * 1024 * 1024) return showError("The PDF exceeds 5 MB.");
  setLoading(`Summarizing ${f.name}`); const form = new FormData(); form.append("file", f); const p = await apiRequest("/api/summarize-pdf", { method: "POST", body: form }); if (!p) return;
  try { const d = unwrapAI(p); resultsTitle.textContent = `Summary of ${f.name}`; results.className = "results-container result-stack"; results.innerHTML = sectionCard("Research question", `<p>${esc(d.research_question)}</p>`) + sectionCard("Methods", bulletList(d.methods)) + sectionCard("Main findings", bulletList(d.main_findings)) + sectionCard("Limitations", bulletList(d.limitations)) + sectionCard("Implications", bulletList(d.implications)) + sectionCard("Key terms", chips(d.key_terms)); } catch (e) { showError(e.message); }
}

const actions = { gene: runGeneSearch, protein: runProteinSearch, disease: runDiseaseSearch, genome: runGenomeSearch, papers: runPaperSearch, structure: runStructureSearch, research: runResearchAssistant, tutor: runTutor, flashcards: runFlashcards, quiz: runQuiz, crispr: runCrispr, mutation: runMutation, "drug-targets": runDrugTargets, protocol: runProtocol, pathway: runPathway, pdf: runPdfSummary };
document.querySelectorAll("[data-action]").forEach(button => button.addEventListener("click", () => actions[button.dataset.action]?.()));
document.querySelectorAll("[data-scroll]").forEach(button => button.addEventListener("click", () => document.getElementById(button.dataset.scroll)?.scrollIntoView({ behavior: "smooth" })));
document.querySelectorAll("input:not([type='file'])").forEach(input => input.addEventListener("keydown", event => { if (event.key === "Enter") input.closest("article")?.querySelector("[data-action]")?.click(); }));
clearResults.addEventListener("click", resetResults);
