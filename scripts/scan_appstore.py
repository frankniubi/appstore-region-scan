import json
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

APPS = {
    "claude": {"id": "6473753684", "bundle_id": "com.anthropic.claude"},
    "chatgpt": {"id": "6448311069", "bundle_id": "com.openai.chat"},
}
REGIONS = ("us", "tr")


def lookup(app_id: str, region: str) -> dict:
    query = urllib.parse.urlencode({"id": app_id, "country": region})
    request = urllib.request.Request(
        f"https://itunes.apple.com/lookup?{query}",
        headers={"User-Agent": "appstore-region-scan/1.0"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = json.load(response)

    results = payload.get("results", [])
    if not results:
        return {"found": False, "app_id": app_id}

    item = results[0]
    return {
        "found": True,
        "app_id": item.get("trackId"),
        "bundle_id": item.get("bundleId"),
        "name": item.get("trackName"),
        "version": item.get("version"),
        "currency": item.get("currency"),
        "price": item.get("price"),
        "formatted_price": item.get("formattedPrice"),
        "rating": item.get("averageUserRating"),
        "rating_count": item.get("userRatingCount"),
        "url": item.get("trackViewUrl"),
        "release_date": item.get("releaseDate"),
    }


def main() -> None:
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "regions": {},
    }

    for region in REGIONS:
        report["regions"][region] = {}
        for name, app in APPS.items():
            report["regions"][region][name] = lookup(app["id"], region)

    output = Path("report/appstore.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    for region, apps in report["regions"].items():
        for name, item in apps.items():
            print(
                f"{region}\t{name}\t{item.get('name', 'NOT_FOUND')}\t"
                f"{item.get('version', '')}\t{item.get('currency', '')}\t"
                f"{item.get('formatted_price', '')}"
            )


if __name__ == "__main__":
    main()
