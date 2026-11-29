from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin
import requests, zipfile, io, json
from bs4 import BeautifulSoup
from config import RAW_CRICSHEET, REQUEST_TIMEOUT
from utils import write_json

DOWNLOADS_PAGE = "https://cricsheet.org/downloads/"
# Stable Cricsheet download endpoints for relevant match categories.
DOWNLOADS = {
    "tests": "https://cricsheet.org/downloads/tests_json.zip",
    "odis": "https://cricsheet.org/downloads/odis_json.zip",
    "t20is": "https://cricsheet.org/downloads/t20s_json.zip",
    "ipl": "https://cricsheet.org/downloads/ipl_json.zip",
}

def discover_downloads():
    """Read Cricsheet's downloads page and retain matching JSON ZIP links when present."""
    try:
        response = requests.get(DOWNLOADS_PAGE, timeout=REQUEST_TIMEOUT)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        found = {}
        for a in soup.find_all("a", href=True):
            href = urljoin(DOWNLOADS_PAGE, a["href"])
            label = (a.get_text(" ", strip=True) + " " + href).lower()
            if ".zip" not in href.lower() or "json" not in label:
                continue
            for key, words in {
                "tests": ("test",), "odis": ("one-day internationals", "odi"),
                "t20is": ("t20 internationals", "t20i"), "ipl": ("indian premier league", "ipl")
            }.items():
                if key not in found and any(word in label for word in words):
                    found[key] = href
        return found
    except requests.RequestException:
        return {}

def extract_cricsheet():
    status = {"retrieved_utc": datetime.now(timezone.utc).isoformat(), "downloads": {}}
    discovered = discover_downloads()
    urls = {**DOWNLOADS, **discovered}
    for category, url in urls.items():
        try:
            response = requests.get(url, timeout=120)
            response.raise_for_status()
            archive_path = RAW_CRICSHEET / f"{category}_json.zip"
            archive_path.write_bytes(response.content)
            extracted = RAW_CRICSHEET / category
            extracted.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(io.BytesIO(response.content)) as archive:
                archive.extractall(extracted)
            status["downloads"][category] = {
                "status": "success", "url": url, "archive": str(archive_path.relative_to(RAW_CRICSHEET.parent.parent)),
                "bytes": len(response.content), "files_extracted": len(list(extracted.rglob("*.json")))
            }
        except Exception as exc:
            status["downloads"][category] = {"status": "failed", "url": url, "reason": str(exc)}
    write_json(RAW_CRICSHEET / "extraction_status.json", status)
    return status

if __name__ == "__main__":
    print(json.dumps(extract_cricsheet(), indent=2))
