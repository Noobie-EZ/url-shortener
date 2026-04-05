from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from url_shortener.app import create_app
from url_shortener.store import LINKS


def test_click_count_increments() -> None:
    LINKS.clear()
    client = create_app().test_client()
    short = client.post("/links", json={"url": "https://example.com"}).get_json()
    client.get(f"/{short['code']}")
    stats = client.get(f"/links/{short['code']}").get_json()
    assert stats["clicks"] == 1