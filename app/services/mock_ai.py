def mock_payload(feature: str, topic: str) -> dict:
    topic = topic.strip() or "Biotechnology"

    if feature == "tutor":
        return {
            "title": f"{topic}: guided lesson — demo mode",
            "overview": f"This structured demo lesson lets you test the {topic} tutor interface without consuming Gemini quota.",
            "key_terms": [
                {"term": "Core concept", "definition": f"The central biological idea behind {topic}."},
                {"term": "Regulation", "definition": "How a biological system controls activity and maintains balance."},
                {"term": "Evidence", "definition": "Observations and experiments used to support a scientific explanation."},
            ],
            "sections": [
                {"heading": "Conceptual foundation", "content": f"Identify the purpose, components, inputs and outputs involved in {topic}."},
                {"heading": "Systems perspective", "content": "Connect molecular events with cellular and organism-level effects."},
                {"heading": "Applications", "content": "Consider uses in research, diagnostics, biotechnology and medicine."},
            ],
            "analogy": "Think of the process as a controlled production line in which each station performs a specific transformation.",
            "common_mistakes": ["Memorizing names without relationships", "Ignoring regulation and cellular location", "Confusing correlation with causation"],
            "self_check": [f"What is the main purpose of {topic}?", "Which components participate?", "How is it regulated?", "What evidence supports the explanation?", "What are the limitations?"],
        }

    if feature == "flashcards":
        cards = [
            (f"What is the central idea of {topic}?", f"Understand {topic} through its purpose, components, interactions and regulation."),
            ("Why are controls important?", "Controls help distinguish the tested effect from background variation and experimental artifacts."),
            ("What is a biomarker?", "A measurable biological characteristic associated with a process, condition or response."),
            ("What is the difference between genotype and phenotype?", "Genotype is genetic information; phenotype is the observable result of genes and environment."),
            ("What is homeostasis?", "The regulated maintenance of relatively stable internal conditions."),
            ("Why are replicates important?", "Replicates help assess reproducibility and biological variation."),
            ("What is a pathway?", "A connected series of biological interactions or reactions producing an outcome."),
            ("What is scientific uncertainty?", "The recognized limits in measurement, evidence and interpretation."),
        ]
        return {"title": f"{topic} flashcards — demo mode", "cards": [{"question": q, "answer": a} for q, a in cards]}

    if feature == "quiz":
        return {
            "title": f"{topic} quiz — demo mode",
            "questions": [
                {"question": f"Which approach best helps understand {topic}?", "options": ["Memorize isolated terms", "Connect purpose, components and regulation", "Ignore evidence", "Use one source only"], "answer_index": 1, "explanation": "A systems approach connects biological purpose, components, interactions and regulation."},
                {"question": "What is the main role of a negative control?", "options": ["Guarantee the hypothesis", "Show the expected result", "Estimate background effects", "Increase sample size"], "answer_index": 2, "explanation": "A negative control reveals background or nonspecific effects."},
                {"question": "Which statement about correlation is correct?", "options": ["It proves causation", "It shows association, not necessarily causation", "It replaces experiments", "It removes confounders"], "answer_index": 1, "explanation": "Correlation alone does not establish causation."},
                {"question": "Why are biological replicates useful?", "options": ["They reduce transparency", "They assess variation across independent samples", "They remove controls", "They guarantee significance"], "answer_index": 1, "explanation": "Biological replicates help assess natural variation and generalizability."},
                {"question": "What should a scientific conclusion include?", "options": ["Only positive results", "Claims stronger than evidence", "Evidence, limitations and uncertainty", "No methods"], "answer_index": 2, "explanation": "Good conclusions align claims with evidence and state limitations."},
            ],
        }

    if feature == "crispr":
        return {
            "gene": topic.upper(),
            "overview": f"Educational CRISPR planning concepts for {topic.upper()} are shown without guide sequences or operational parameters.",
            "gene_function": f"Researchers first confirm the function, transcripts and biological context of {topic.upper()}.",
            "research_contexts": ["Loss-of-function studies", "Gene regulation studies", "Disease-model research", "Functional genomics"],
            "cas_system_concepts": ["Cas proteins are programmable nucleases", "Guide RNA provides target recognition", "Different Cas systems have different PAM requirements"],
            "pam_concept": "A PAM is a short motif required by a particular Cas protein near a target region.",
            "targeting_considerations": ["Transcript choice", "Domain context", "Genomic uniqueness", "Cell-type relevance"],
            "off_target_considerations": ["Sequence similarity elsewhere", "Chromatin accessibility", "Independent validation", "Multiple prediction tools"],
            "essential_controls": ["Non-targeting control", "Positive editing control", "Unedited control", "Independent guide comparison"],
            "validation_categories": ["DNA-level confirmation", "RNA-level assessment", "Protein-level assessment", "Functional phenotype assessment"],
            "ethical_and_safety_notes": ["Follow institutional review and biosafety procedures", "Avoid clinical interpretation without qualified oversight", "Consider unintended effects"],
            "trusted_resources": ["NCBI Gene", "Ensembl", "UniProt", "RCSB PDB", "Peer-reviewed CRISPR literature"],
        }

    if feature == "mutation":
        return {
            "notation": topic,
            "plain_language_interpretation": f"This demo explains the notation components of {topic} but does not determine clinical significance.",
            "notation_components": ["Gene symbol identifies the gene", "Prefix identifies reference-sequence level", "Numbers indicate position", "Suffix describes the sequence change"],
            "possible_consequence_categories": ["Synonymous", "Missense", "Nonsense", "Frameshift", "Splicing effect", "Regulatory effect"],
            "evidence_needed": ["Correct reference transcript", "Population frequency", "Functional evidence", "Segregation evidence", "Clinical database review"],
            "limitations": ["Notation alone is insufficient for diagnosis", "Transcript choice can change numbering", "Classification can change with new evidence"],
        }

    if feature == "drug_targets":
        return {
            "topic": topic,
            "overview": f"This demo separates established target classes from research-stage hypotheses related to {topic}.",
            "established_target_classes": [
                {"name": "Receptor signaling proteins", "class": "Cell signaling", "mechanism_summary": "Modulating receptor activity can alter downstream growth and survival pathways.", "evidence_status": "Established class"},
                {"name": "DNA repair machinery", "class": "Genome maintenance", "mechanism_summary": "Targeting repair dependencies can influence sensitivity to genomic stress.", "evidence_status": "Context-dependent evidence"},
            ],
            "investigational_target_classes": [
                {"name": "Metabolic vulnerabilities", "rationale": "Altered metabolism may create selective dependencies.", "evidence_status": "Research stage"},
                {"name": "Microenvironment pathways", "rationale": "Cell–cell interactions may support disease progression.", "evidence_status": "Research stage"},
            ],
            "caveats": ["Target relevance depends on disease subtype", "Preclinical evidence may not translate clinically", "This is not treatment advice"],
        }

    if feature == "disease":
        return {
            "name": topic,
            "definition": f"{topic} is shown in demo mode so the disease interface can be tested without live AI.",
            "biological_basis": "Disease mechanisms often involve interacting genetic, molecular, cellular and environmental factors.",
            "established_risk_factors": ["Age or exposure context", "Family history where relevant", "Environmental and lifestyle factors"],
            "associated_genes_or_biomarkers": ["Associations should be evaluated in trusted research and clinical databases"],
            "research_directions": ["Earlier detection", "Mechanism-based classification", "Improved models", "Biomarker validation"],
            "limitations": ["Educational overview only", "Not a diagnosis", "Associations vary across populations and subtypes"],
        }

    if feature == "research":
        return {
            "answer": f"This demo shows how a structured literature-grounded answer about '{topic}' will appear.",
            "key_findings": ["Interpretation should follow the supplied evidence", "Study design affects confidence", "Independent replication strengthens conclusions"],
            "uncertainties": ["Limited sample size", "Model-system limitations", "Potential confounding variables"],
            "source_titles_used": [],
        }

    if feature == "pdf":
        return {
            "research_question": "What biological question does the uploaded paper investigate?",
            "methods": ["Live AI extracts and summarizes methods reported in the PDF", "Demo mode does not infer private file details"],
            "main_findings": ["The PDF-processing route and structured results interface are functioning in demo mode"],
            "limitations": ["This is fallback demo data because live Gemini was unavailable or quota-limited"],
            "implications": ["The complete interface can be tested without additional AI requests"],
            "key_terms": ["research question", "methods", "findings", "limitations", "implications"],
        }

    raise ValueError(f"Unknown mock feature: {feature}")
