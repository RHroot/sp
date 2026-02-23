import concurrent.futures
import os
import re
import sys
from urllib.parse import quote

import requests

# ----------------------------
# Configuration
# ----------------------------

HEADERS = {"User-Agent": "sp-cli/8.0"}

DDG_API = "https://api.duckduckgo.com/"
WIKI_SUMMARY = "https://en.wikipedia.org/api/rest_v1/page/summary/{}"

session = requests.Session()
session.headers.update(HEADERS)


# ----------------------------
# Terminal Detection
# ----------------------------


def is_kitty():
    return "KITTY_WINDOW_ID" in os.environ


# ----------------------------
# Helpers
# ----------------------------


def extract_number(text):
    return re.search(r"\b\d+\b", text)


def rewrite_query(query):
    q = query.lower()
    if "how many" in q and "war" in q:
        return "india pakistan wars conflicts"
    return query


# ----------------------------
# DuckDuckGo Text
# ----------------------------


def fetch_text(query):
    params = {
        "q": query,
        "format": "json",
        "no_redirect": 1,
        "no_html": 1,
        "skip_disambig": 1,
    }

    try:
        r = session.get(DDG_API, params=params, timeout=5)
        if not r.ok:
            return None, None

        data = r.json()

        if data.get("AbstractText"):
            return data.get("Heading", query), data["AbstractText"]

        for topic in data.get("RelatedTopics", []):
            if "Text" in topic:
                title = topic.get("FirstURL", "").split("/")[-1].replace("_", " ")
                return title, topic["Text"]

    except:
        pass

    return None, None


# ----------------------------
# Wikipedia Image
# ----------------------------


def fetch_wikipedia_image(title):
    try:
        r = session.get(WIKI_SUMMARY.format(quote(title)), timeout=5)
        if not r.ok:
            return None

        data = r.json()
        if "thumbnail" in data:
            return data["thumbnail"]["source"]

    except:
        pass

    return None


# ----------------------------
# Main
# ----------------------------


def main():
    if len(sys.argv) < 2:
        print("Usage: search <query>")
        sys.exit(1)

    original_query = " ".join(sys.argv[1:])
    query = rewrite_query(original_query)

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        text_future = executor.submit(fetch_text, query)
        title, text = text_future.result()

        if not text:
            print("No useful result found.")
            return

        image_future = executor.submit(fetch_wikipedia_image, title)

    image_url = image_future.result()

    # ----------------------------
    # Print Text
    # ----------------------------

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)
    print(text)
    print("=" * 60)

    # ----------------------------
    # Inline Image Rendering
    # ----------------------------

    if not is_kitty() or not image_url:
        return

    try:
        img_data = session.get(image_url, timeout=5).content
        img_path = "/tmp/sp_thumb.jpg"

        with open(img_path, "wb") as f:
            f.write(img_data)

        # Print newline so image appears BELOW text
        print()

        # Inline rendering (no overlay, no absolute placement)
        os.system(f"kitty +kitten icat --transfer-mode stream {img_path}")

    except:
        pass


if __name__ == "__main__":
    main()
