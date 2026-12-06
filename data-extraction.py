import json
from pathlib import Path

import requests

URL = "https://www.loc.gov/free-to-use/libraries/"

base_dir = Path.home()
saved_json = base_dir / "ftu-libraries-set-info.json"


def save_set_json():
    response = requests.get(
        URL,
        params={"fo": "json"},
        timeout=30,
    )
    response.raise_for_status()

    data = response.json()

    saved_json.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print("content type:", type(data.get("content")).__name__)
    print("pages type:", type(data.get("pages")).__name__)


    print("\nTitles and links in pages:")
    for page in data.get("pages", []):
        for child in page.get("children", []):
            print(f"- {child.get('title')} | {child.get('link')}")


    matches = []

    def search_for_libraries(obj):
        if isinstance(obj, dict):
            title = obj.get("title", "")
            link = obj.get("link", "")
            url = obj.get("url", "")

            if (
                title.lower() == "libraries"
                or link.rstrip("/").endswith("/free-to-use/libraries")
                or url.rstrip("/").endswith("/free-to-use/libraries")
            ):
                matches.append(obj)

            for value in obj.values():
                search_for_libraries(value)

        elif isinstance(obj, list):
            for value in obj:
                search_for_libraries(value)

    search_for_libraries(data)

    if matches:
        print("\nFound matching Libraries entry:")
        print(json.dumps(matches, indent=2, ensure_ascii=False))
    else:
        print("\nNo separate Libraries entry found in the returned JSON.")

    print(f"\nSaved JSON to {saved_json}")
    print("Top-level keys:", list(data.keys()))


save_set_json()


