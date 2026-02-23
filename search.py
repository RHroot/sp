import os
import re
import sys
from urllib.parse import quote

import requests

# ----------------------------
# Configuration
# ----------------------------

HEADERS = {"User-Agent": "wiki-cli/1.0"}
WIKI_SEARCH = "https://en.wikipedia.org/w/api.php"
WIKI_SUMMARY = "https://en.wikipedia.org/api/rest_v1/page/summary/{}"
WIKI_MEDIA = "https://en.wikipedia.org/api/rest_v1/page/media-list/{}"

session = requests.Session()
session.headers.update(HEADERS)


# ----------------------------
# Terminal Detection (Correct)
# ----------------------------


def is_kitty():
    # This exists ONLY when actually running inside kitty
    return "KITTY_WINDOW_ID" in os.environ


# ----------------------------
# Helpers
# ----------------------------


def extract_number(text):
    return re.search(r"\b\d+\b", text)


def rewrite_query(query):
    q = query.lower()

    # Special logic for counting wars
    if "how many" in q and "war" in q:
        return "india pakistan wars conflicts"

    return query


# ----------------------------
# Wikipedia API Functions
# ----------------------------


def search_wikipedia(query):
    params = {"action": "query", "list": "search", "srsearch": query, "format": "json"}

    try:
        r = session.get(WIKI_SEARCH, params=params, timeout=5)
        if not r.ok:
            return []
        return r.json().get("query", {}).get("search", [])[:5]
    except:
        return []


def fetch_summary(title):
    try:
        r = session.get(WIKI_SUMMARY.format(quote(title)), timeout=5)
        if not r.ok:
            return None
        return r.json()
    except:
        return None


def fetch_image(title, summary_data):
    # 1️⃣ Try summary thumbnail first (fastest path)
    if "thumbnail" in summary_data:
        return summary_data["thumbnail"]["source"]

    # 2️⃣ Fallback to media API
    try:
        r = session.get(WIKI_MEDIA.format(quote(title)), timeout=5)
        if not r.ok:
            return None

        data = r.json()
        for item in data.get("items", []):
            if "srcset" in item:
                return item["srcset"][0]["src"]
    except:
        return None

    return None


# ----------------------------
# Main Logic
# ----------------------------


def main():
    if len(sys.argv) < 2:
        print("Usage: search <query>")
        sys.exit(1)

    original_query = " ".join(sys.argv[1:])
    query = rewrite_query(original_query)

    results = search_wikipedia(query)

    best_summary = None
    best_score = -1

    for item in results:
        title = item["title"]
        summary = fetch_summary(title)

        if not summary or "extract" not in summary:
            continue

        text = summary["extract"]
        title_lower = title.lower()
        score = 0

        # Prefer aggregation pages for "how many" war queries
        if "how many" in original_query.lower():
            if "wars and conflicts" in title_lower:
                score += 10
            elif "wars" in title_lower and "war of" not in title_lower:
                score += 6
            if extract_number(text):
                score += 3

        # General light relevance
        if "war" in title_lower:
            score += 1

        if score > best_score:
            best_score = score
            best_summary = summary

    if not best_summary:
        print("No useful result found.")
        return

    title = best_summary["title"]
    text = best_summary["extract"]

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)
    print(text)
    print("=" * 60 + "\n")

    # ----------------------------
    # Image Rendering (Kitty Only)
    # ----------------------------

    if not is_kitty():
        return  # Prevents timeout in Alacritty or other terminals

    image_url = fetch_image(title, best_summary)
    if not image_url:
        return

    try:
        img_data = session.get(image_url, timeout=5).content
        img_path = "/tmp/wiki_thumb.jpg"

        with open(img_path, "wb") as f:
            f.write(img_data)

        os.system(f"kitty +kitten icat {img_path}")
    except:
        pass


if __name__ == "__main__":
    main()
