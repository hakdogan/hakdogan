"""Add new Medium articles to the Writing section of README.md.

Existing entries are never rewritten, so links added by hand are kept. Articles
beyond the newest VISIBLE ones move to the "Earlier articles" list.
"""
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED = "https://medium.com/feed/@hakdogan"
README = Path(__file__).resolve().parent.parent / "README.md"
VISIBLE = 5

SECTION = re.compile(
    r"(?P<head>## Writing\n\n)(?P<recent>(?:- .*\n)+)"
    r"(?P<middle>\n<details>\n<summary><b>Earlier articles</b></summary>\n\n)"
    r"(?P<earlier>(?:- .*\n)+)"
)


def fetch():
    request = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def new_entries(feed, readme):
    """Entries published after the newest article the README already lists."""
    entries = []
    for item in ET.fromstring(feed).iter("item"):
        if item.find("category") is None:  # replies to other posts have no tags
            continue
        url = item.findtext("link").split("?")[0]
        post_id = re.search(r"-([0-9a-f]{8,})$", url)
        if not post_id:
            continue
        if f"-{post_id[1]})" in readme:
            return entries
        title = re.sub(r"([\\\[\]<>*_`])", r"\\\1", " ".join(item.findtext("title").split()))
        date = parsedate_to_datetime(item.findtext("pubDate"))
        entries.append(f"- [{title}]({url}) · {date:%b %Y}\n")
    sys.exit("No article of the feed is listed in the README; not changing it")


def main():
    readme = README.read_text(encoding="utf-8")
    section = SECTION.search(readme)
    if not section:
        sys.exit("The Writing section of README.md does not have the expected layout")
    try:
        feed = fetch()
    except (urllib.error.URLError, TimeoutError) as error:
        print(f"::warning::Medium feed not available, trying again tomorrow: {error}")
        return
    entries = new_entries(feed, readme)
    if not entries:
        print("No new articles")
        return
    recent = entries + section["recent"].splitlines(keepends=True)
    updated = (
        section["head"] + "".join(recent[:VISIBLE])
        + section["middle"] + "".join(recent[VISIBLE:]) + section["earlier"]
    )
    README.write_text(readme[:section.start()] + updated + readme[section.end():], encoding="utf-8")
    print("Added:\n" + "".join(entries))


if __name__ == "__main__":
    main()
