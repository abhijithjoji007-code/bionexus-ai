from app.cache import get_cache, set_cache
from app.services.http import get_json

BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

async def search_papers(query: str, page_size: int = 8) -> dict:
    query = query.strip()
    page_size = max(1, min(page_size, 20))
    cache_key = f"papers:{query.lower()}:{page_size}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    data = await get_json(
        BASE,
        params={
            "query": query,
            "format": "json",
            "pageSize": page_size,
            "resultType": "core",
            "sort": "CITED desc",
        },
    )
    papers = []
    for item in data.get("resultList", {}).get("result", []):
        source = item.get("source", "")
        paper_id = item.get("id", "")
        papers.append({
            "id": paper_id,
            "source": source,
            "title": item.get("title", "Untitled"),
            "authors": item.get("authorString", "Unknown authors"),
            "journal": item.get("journalTitle", ""),
            "year": item.get("pubYear", ""),
            "abstract": item.get("abstractText", ""),
            "doi": item.get("doi", ""),
            "cited_by": item.get("citedByCount", 0),
            "is_open_access": item.get("isOpenAccess") == "Y",
            "url": f"https://europepmc.org/article/{source}/{paper_id}" if source and paper_id else "",
        })
    result = {"query": query, "count": data.get("hitCount", 0), "papers": papers}
    set_cache(cache_key, result, ttl_seconds=900)
    return result
