from datetime import datetime, timezone
import requests
from config import API_BASE_URL, API_KEY, REQUEST_TIMEOUT, RAW_API
from utils import write_json

HEADERS = {"Accept": "application/json"}

def api_get(path, params=None):
    if not API_KEY:
        return {"status": "skipped", "reason": "CRICKET_API_KEY is not configured"}
    headers = dict(HEADERS)
    headers["Authorization"] = f"Bearer {API_KEY}"
    url = f"{API_BASE_URL.rstrip('/')}/{path.lstrip('/')}"
    try:
        response = requests.get(url, headers=headers, params=params, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        return {"status": "success", "payload": response.json(), "url": response.url}
    except requests.RequestException as exc:
        return {"status": "failed", "reason": str(exc)}
    except ValueError as exc:
        return {"status": "failed", "reason": f"Invalid JSON response: {exc}"}

def extract_api():
    status = {"retrieved_utc": datetime.now(timezone.utc).isoformat(), "steps": {}}
    search = api_get("search", {"q": "MS Dhoni"})
    status["steps"]["player_search"] = {k:v for k,v in search.items() if k != "payload"}
    if search.get("status") != "success":
        write_json(RAW_API / "extraction_status.json", status)
        return status
    write_json(RAW_API / "player_search.json", search["payload"])
    payload = search["payload"].get("data", [])
    if isinstance(payload, dict):
        payload = payload.get("players", [payload])
    candidates = payload if isinstance(payload, list) else []
    player = next((p for p in candidates if "dhoni" in str(p.get("name", "")).lower()), None)
    if not player:
        status["steps"]["career_stats"] = {"status": "failed", "reason": "MS Dhoni was not found in API search results"}
    else:
        slug = player.get("player") or player.get("address") or player.get("slug") or player.get("id")
        status["player_reference"] = slug
        if slug:
            stats = api_get(f"players/{slug}/stats")
            status["steps"]["career_stats"] = {k:v for k,v in stats.items() if k != "payload"}
            if stats.get("status") == "success":
                write_json(RAW_API / "career_stats.json", stats["payload"])
        else:
            status["steps"]["career_stats"] = {"status": "failed", "reason": "Player address missing in search result"}
    # The API documents /players/{player}/innings as an archive/sample endpoint.
    # Try it separately; plan restrictions are reported, never bypassed.
    if player:
        slug = player.get("player") or player.get("address") or player.get("slug") or player.get("id")
        if slug:
            innings = api_get(f"players/{slug}/innings")
            status["steps"]["batting_log"] = {k:v for k,v in innings.items() if k != "payload"}
            if innings.get("status") == "success":
                write_json(RAW_API / "batting_log.json", innings["payload"])
    write_json(RAW_API / "extraction_status.json", status)
    return status
