TEXT_LIST = {"type": "array", "items": {"type": "string"}}

FLASHCARD_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "cards": {
            "type": "array", "minItems": 6, "maxItems": 10,
            "items": {"type": "object", "properties": {
                "question": {"type": "string"}, "answer": {"type": "string"}},
                "required": ["question", "answer"]},
        },
    },
    "required": ["title", "cards"],
}

QUIZ_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "questions": {
            "type": "array", "minItems": 3, "maxItems": 10,
            "items": {"type": "object", "properties": {
                "question": {"type": "string"},
                "options": {"type": "array", "minItems": 4, "maxItems": 4, "items": {"type": "string"}},
                "answer_index": {"type": "integer", "minimum": 0, "maximum": 3},
                "explanation": {"type": "string"}},
                "required": ["question", "options", "answer_index", "explanation"]},
        },
    },
    "required": ["title", "questions"],
}

TUTOR_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"}, "overview": {"type": "string"},
        "key_terms": {"type": "array", "items": {"type": "object", "properties": {
            "term": {"type": "string"}, "definition": {"type": "string"}},
            "required": ["term", "definition"]}},
        "sections": {"type": "array", "items": {"type": "object", "properties": {
            "heading": {"type": "string"}, "content": {"type": "string"}},
            "required": ["heading", "content"]}},
        "analogy": {"type": "string"}, "common_mistakes": TEXT_LIST, "self_check": TEXT_LIST,
    },
    "required": ["title", "overview", "key_terms", "sections", "analogy", "common_mistakes", "self_check"],
}

CRISPR_SCHEMA = {
    "type": "object",
    "properties": {
        "gene": {"type": "string"}, "overview": {"type": "string"}, "gene_function": {"type": "string"},
        "research_contexts": TEXT_LIST, "cas_system_concepts": TEXT_LIST, "pam_concept": {"type": "string"},
        "targeting_considerations": TEXT_LIST, "off_target_considerations": TEXT_LIST,
        "essential_controls": TEXT_LIST, "validation_categories": TEXT_LIST,
        "ethical_and_safety_notes": TEXT_LIST, "trusted_resources": TEXT_LIST,
    },
    "required": ["gene", "overview", "gene_function", "research_contexts", "cas_system_concepts", "pam_concept",
                 "targeting_considerations", "off_target_considerations", "essential_controls", "validation_categories",
                 "ethical_and_safety_notes", "trusted_resources"],
}

MUTATION_SCHEMA = {
    "type": "object",
    "properties": {
        "notation": {"type": "string"}, "plain_language_interpretation": {"type": "string"},
        "notation_components": TEXT_LIST, "possible_consequence_categories": TEXT_LIST,
        "evidence_needed": TEXT_LIST, "limitations": TEXT_LIST,
    },
    "required": ["notation", "plain_language_interpretation", "notation_components",
                 "possible_consequence_categories", "evidence_needed", "limitations"],
}

DISEASE_SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": "string"}, "definition": {"type": "string"}, "biological_basis": {"type": "string"},
        "established_risk_factors": TEXT_LIST, "associated_genes_or_biomarkers": TEXT_LIST,
        "research_directions": TEXT_LIST, "limitations": TEXT_LIST,
    },
    "required": ["name", "definition", "biological_basis", "established_risk_factors",
                 "associated_genes_or_biomarkers", "research_directions", "limitations"],
}

RESEARCH_SCHEMA = {
    "type": "object",
    "properties": {"answer": {"type": "string"}, "key_findings": TEXT_LIST,
                   "uncertainties": TEXT_LIST, "source_titles_used": TEXT_LIST},
    "required": ["answer", "key_findings", "uncertainties", "source_titles_used"],
}

DRUG_TARGET_SCHEMA = {
    "type": "object",
    "properties": {
        "topic": {"type": "string"}, "overview": {"type": "string"},
        "established_target_classes": {"type": "array", "items": {"type": "object", "properties": {
            "name": {"type": "string"}, "class": {"type": "string"},
            "mechanism_summary": {"type": "string"}, "evidence_status": {"type": "string"}},
            "required": ["name", "class", "mechanism_summary", "evidence_status"]}},
        "investigational_target_classes": {"type": "array", "items": {"type": "object", "properties": {
            "name": {"type": "string"}, "rationale": {"type": "string"}, "evidence_status": {"type": "string"}},
            "required": ["name", "rationale", "evidence_status"]}},
        "caveats": TEXT_LIST,
    },
    "required": ["topic", "overview", "established_target_classes", "investigational_target_classes", "caveats"],
}

PAPER_SUMMARY_SCHEMA = {
    "type": "object",
    "properties": {"research_question": {"type": "string"}, "methods": TEXT_LIST,
                   "main_findings": TEXT_LIST, "limitations": TEXT_LIST,
                   "implications": TEXT_LIST, "key_terms": TEXT_LIST},
    "required": ["research_question", "methods", "main_findings", "limitations", "implications", "key_terms"],
}
