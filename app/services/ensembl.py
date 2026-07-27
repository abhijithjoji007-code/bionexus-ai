from urllib.parse import quote
from app.cache import get_cache, set_cache
from app.services.http import get_json

BASE = "https://rest.ensembl.org"

async def lookup_symbol(symbol: str, species: str = "homo_sapiens") -> dict:
    symbol = symbol.strip()
    cache_key = f"ensembl:{species}:{symbol.lower()}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    url = f"{BASE}/lookup/symbol/{species}/{quote(symbol)}"
    try:
        data = await get_json(url, params={"expand": 1}, headers={"Content-Type": "application/json"})
    except Exception:
        return {"found": False, "message": f"No Ensembl record found for {symbol}."}

    transcripts = []
    for transcript in data.get("Transcript", [])[:20]:
        transcripts.append({
            "id": transcript.get("id"),
            "start": transcript.get("start"),
            "end": transcript.get("end"),
            "strand": transcript.get("strand"),
            "biotype": transcript.get("biotype"),
        })

    result = {
        "found": True,
        "id": data.get("id"),
        "display_name": data.get("display_name", symbol),
        "species": data.get("species", species),
        "seq_region_name": data.get("seq_region_name"),
        "start": data.get("start"),
        "end": data.get("end"),
        "strand": data.get("strand"),
        "biotype": data.get("biotype"),
        "description": data.get("description", ""),
        "transcripts": transcripts,
        "source_url": f"https://www.ensembl.org/Homo_sapiens/Gene/Summary?g={data.get('id', '')}",
    }
    set_cache(cache_key, result)
    return result
