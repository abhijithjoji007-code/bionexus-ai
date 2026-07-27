from urllib.parse import quote
from app.cache import get_cache, set_cache
from app.services.http import get_json

BASE = "https://rest.uniprot.org/uniprotkb/search"

async def search_protein(query: str, organism_id: int = 9606) -> dict:
    query = query.strip()
    cache_key = f"protein:{query.lower()}:{organism_id}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    params = {
        "query": f"({query}) AND (organism_id:{organism_id})",
        "format": "json",
        "size": 1,
        "fields": ",".join([
            "accession", "id", "protein_name", "gene_names",
            "organism_name", "length", "mass", "cc_function",
            "cc_subcellular_location", "sequence"
        ]),
    }
    data = await get_json(BASE, params=params, headers={"Accept": "application/json"})
    rows = data.get("results", [])
    if not rows:
        return {"found": False, "message": f"No UniProt protein found for {query}."}

    row = rows[0]
    accession = row.get("primaryAccession", "")
    protein_desc = row.get("proteinDescription", {})
    recommended = protein_desc.get("recommendedName", {}).get("fullName", {}).get("value")
    submitted = protein_desc.get("submissionNames", [])
    name = recommended or (submitted[0].get("fullName", {}).get("value") if submitted else row.get("uniProtkbId"))

    comments = row.get("comments", [])
    functions, locations = [], []
    for comment in comments:
        ctype = comment.get("commentType")
        texts = [t.get("value", "") for t in comment.get("texts", [])]
        if ctype == "FUNCTION":
            functions.extend(texts)
        if ctype == "SUBCELLULAR LOCATION":
            for loc in comment.get("subcellularLocations", []):
                value = loc.get("location", {}).get("value")
                if value:
                    locations.append(value)

    genes = []
    for gene in row.get("genes", []):
        gene_name = gene.get("geneName", {}).get("value")
        if gene_name:
            genes.append(gene_name)

    seq = row.get("sequence", {})
    result = {
        "found": True,
        "accession": accession,
        "entry_id": row.get("uniProtkbId", ""),
        "name": name or "Unknown protein",
        "genes": genes,
        "organism": row.get("organism", {}).get("scientificName", ""),
        "length": seq.get("length"),
        "mass": seq.get("molWeight"),
        "sequence": seq.get("value", ""),
        "function": " ".join(functions) or "No reviewed function comment returned.",
        "locations": locations,
        "source_url": f"https://www.uniprot.org/uniprotkb/{accession}/entry",
    }
    set_cache(cache_key, result)
    return result
