from app.cache import get_cache, set_cache
from app.config import NCBI_EMAIL, NCBI_TOOL
from app.services.http import get_json

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils"

async def search_gene(symbol: str, organism: str = "Homo sapiens") -> dict:
    symbol = symbol.strip()
    cache_key = f"gene:{symbol.lower()}:{organism.lower()}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    common = {"retmode": "json", "email": NCBI_EMAIL, "tool": NCBI_TOOL}
    search = await get_json(
        f"{BASE}/esearch.fcgi",
        {
            **common,
            "db": "gene",
            "term": f"{symbol}[Gene Name] AND {organism}[Organism]",
            "retmax": 1,
        },
    )
    ids = search.get("esearchresult", {}).get("idlist", [])
    if not ids:
        return {"found": False, "message": f"No gene found for {symbol} in {organism}."}

    gene_id = ids[0]
    summary = await get_json(
        f"{BASE}/esummary.fcgi",
        {**common, "db": "gene", "id": gene_id},
    )
    record = summary.get("result", {}).get(gene_id, {})
    genomic = record.get("genomicinfo", [])
    location = genomic[0] if genomic else {}

    result = {
        "found": True,
        "gene_id": gene_id,
        "symbol": record.get("name", symbol),
        "full_name": record.get("description", ""),
        "summary": record.get("summary", "No summary available."),
        "chromosome": record.get("chromosome", "Unknown"),
        "map_location": record.get("maplocation", "Unknown"),
        "organism": record.get("organism", {}).get("scientificname", organism),
        "aliases": record.get("otheraliases", ""),
        "nomenclature": record.get("nomenclaturename", ""),
        "genomic_accession": location.get("chraccver", ""),
        "start": location.get("chrstart"),
        "stop": location.get("chrstop"),
        "source_url": f"https://www.ncbi.nlm.nih.gov/gene/{gene_id}",
    }
    set_cache(cache_key, result)
    return result
