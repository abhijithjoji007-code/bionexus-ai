PATHWAYS = {
    "glycolysis": {
        "name": "Glycolysis",
        "location": "Cytosol",
        "purpose": "Converts glucose into pyruvate while producing ATP and NADH.",
        "steps": [
            "Energy investment: glucose is phosphorylated and rearranged.",
            "Cleavage: a six-carbon intermediate splits into two three-carbon molecules.",
            "Energy payoff: oxidation and substrate-level phosphorylation produce NADH and ATP.",
        ],
        "key_enzymes": ["Hexokinase", "Phosphofructokinase-1", "Pyruvate kinase"],
    },
    "tca": {
        "name": "TCA cycle",
        "location": "Mitochondrial matrix in eukaryotes",
        "purpose": "Oxidizes acetyl-CoA and supplies reducing equivalents for respiration.",
        "steps": [
            "Acetyl-CoA combines with oxaloacetate.",
            "Sequential oxidation and decarboxylation reactions release carbon dioxide.",
            "Oxaloacetate is regenerated.",
        ],
        "key_enzymes": ["Citrate synthase", "Isocitrate dehydrogenase", "Alpha-ketoglutarate dehydrogenase"],
    },
    "mapk": {
        "name": "MAPK signaling",
        "location": "Cell membrane to nucleus",
        "purpose": "Relays extracellular signals controlling proliferation, differentiation and stress responses.",
        "steps": ["Receptor activation", "RAS activation", "RAF-MEK-ERK kinase cascade", "Gene regulation"],
        "key_enzymes": ["RAF", "MEK", "ERK"],
    },
    "jak-stat": {
        "name": "JAK-STAT signaling",
        "location": "Cell membrane to nucleus",
        "purpose": "Transmits cytokine signals directly to transcriptional responses.",
        "steps": ["Ligand binding", "JAK activation", "STAT phosphorylation", "STAT dimerization", "Nuclear transcription"],
        "key_enzymes": ["JAK1/2/3", "TYK2", "STAT proteins"],
    },
}

PROTOCOLS = {
    "pcr": {
        "name": "PCR — educational overview",
        "purpose": "Amplifies a selected DNA region.",
        "stages": ["Template and primer planning", "Reaction setup", "Thermal cycling", "Product verification"],
        "controls": ["No-template control", "Positive control", "Size standard during analysis"],
        "safety": ["Use suitable PPE", "Separate pre- and post-amplification areas", "Follow institutional SOPs"],
        "troubleshooting": ["No product", "Non-specific products", "Contamination", "Unexpected product size"],
    },
    "western-blot": {
        "name": "Western blot — educational overview",
        "purpose": "Detects a selected protein in a sample using antibodies.",
        "stages": ["Protein separation", "Transfer to membrane", "Blocking", "Antibody detection", "Signal interpretation"],
        "controls": ["Loading control", "Positive control", "Secondary-antibody-only control when appropriate"],
        "safety": ["Follow chemical SDS guidance", "Use electrical equipment correctly", "Dispose of reagents under local rules"],
        "troubleshooting": ["Weak signal", "High background", "Uneven transfer", "Unexpected band pattern"],
    },
    "gram-stain": {
        "name": "Gram stain — educational overview",
        "purpose": "Differentiates broad bacterial groups based on cell-envelope staining behavior.",
        "stages": ["Sample preparation", "Primary staining", "Differentiation", "Counterstaining", "Microscopy interpretation"],
        "controls": ["Known Gram-positive control", "Known Gram-negative control"],
        "safety": ["Treat unknown cultures as potentially hazardous", "Use institutional biosafety procedures"],
        "troubleshooting": ["Over-decolorization", "Under-decolorization", "Old culture", "Thick smear"],
    },
}
