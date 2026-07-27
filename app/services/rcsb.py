from app.cache import get_cache, set_cache
from app.services.http import get_json

BASE = "https://data.rcsb.org/rest/v1/core/entry"

async def get_structure(pdb_id: str) -> dict:
    pdb_id = pdb_id.strip().upper()
    cache_key = f"pdb:{pdb_id}"
    cached = get_cache(cache_key)
    if cached:
        return cached

    try:
        data = await get_json(f"{BASE}/{pdb_id}")
    except Exception:
        return {"found": False, "message": f"PDB structure {pdb_id} was not found."}

    info = data.get("rcsb_entry_info", {})
    citation = data.get("rcsb_primary_citation", {})
    result = {
        "found": True,
        "pdb_id": pdb_id,
        "title": data.get("struct", {}).get("title", ""),
        "method": (
            ", ".join(info.get("experimental_method", []))
            if isinstance(info.get("experimental_method"), list)
            else info.get("experimental_method", "Not available")
        ),
        "resolution": (info.get("resolution_combined") or [None])[0],
        "polymer_entity_count": info.get("polymer_entity_count"),
        "deposited_atom_count": info.get("deposited_atom_count"),
        "citation_title": citation.get("title", ""),
        "source_url": f"https://www.rcsb.org/structure/{pdb_id}",
        "structure_url": f"https://files.rcsb.org/download/{pdb_id}.cif",
    }
    set_cache(cache_key, result)
    return result
