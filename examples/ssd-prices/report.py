"""Read the retained offers, or extract the same fields from fresh Scrapeless results."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VIEWS = ("shopping", "amazon", "detail")


class PageTitle(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = False
        self.title = ""

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.active = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.active = False

    def handle_data(self, text):
        if self.active:
            self.title += text


def pick(row, keys):
    return {key: row[key] for key in keys if key in row}


def extract(view, raw):
    if view == "shopping":
        return [pick(row, ("position", "title", "price", "source", "second_hand_condition"))
                for row in raw["shopping_results"]]
    if view == "amazon":
        results = raw["result"]["result"]
        return {group: [pick(row, ("pos", "asin", "price", "title", "url")) for row in results[group]]
                for group in ("organic", "paid")}
    parser = PageTitle()
    parser.feed(raw["html"])
    detail = pick(raw["result"], ("asin", "title", "final_price", "availability", "url"))
    return {**detail, "html_title": parser.title.strip()}


def show(view, data):
    if view == "detail":
        for key in ("asin", "final_price", "availability", "html_title"):
            print(f"{key}: {data[key]}")
    elif view == "shopping":
        for row in data:
            print(f"#{row['position']:02} {row['price']} | {row['source']} | {row.get('second_hand_condition') or 'condition unspecified'}")
            print("    " + row["title"])
    else:
        for row in data["organic"]:
            print(f"#{row['pos']:02} {row['price']} | {row['asin']} | {row['title']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("view", choices=VIEWS)
    parser.add_argument("--raw", type=Path, help="Read a full Scrapeless response instead of the retained sample.")
    parser.add_argument("--json", action="store_true", help="Print the selected source fields as JSON.")
    args = parser.parse_args()
    source = args.raw or ROOT / "snapshot" / (args.view + ".json")
    data = json.loads(source.read_text(encoding="utf-8"))
    if args.raw:
        data = extract(args.view, data)
    if args.json:
        print(json.dumps(data, ensure_ascii=True, indent=2))
    else:
        show(args.view, data)
