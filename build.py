"""Write README.md and README.ko.md from papers.json and the texts in pages/.

Usage:
    python build.py          write both pages
    python build.py --card   also draw assets/card.png again (needs Google Chrome)
    python build.py --check  write nothing, fail when a page is out of date
"""

import argparse
import json
import sys
from pathlib import Path

from card import draw_card

ROOT = Path(__file__).parent
ACCOUNT = "https://github.com/tryumanshow"
ARXIV = "https://arxiv.org/abs"
MARK = "<!-- papers -->\n"
LONGEST_GAP = 60

PAGES = {"en": "README.md", "ko": "README.ko.md"}
COLUMNS = {
    "en": ("Code", "Paper", "Baseline → this code", "Authors' score", "Our model", "What did not match"),
    "ko": ("코드", "논문", "비교 대상 → 이 코드", "저자 코드 점수", "측정에 쓴 모델", "논문과 다른 점"),
}
SUMMARY = {"en": "More about {}", "ko": "{} 자세히 보기"}
DETAILS = {
    "en": {"does": "What it does", "result": "Result", "model": "Model", "mismatch": "What did not match"},
    "ko": {"does": "하는 일", "result": "결과", "model": "모델", "mismatch": "논문과 다른 점"},
}


def load_topics() -> list[dict]:
    """Return the topics of papers.json after checking every paper."""
    topics = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))["topics"]
    for topic in topics:
        for paper in topic["papers"]:
            check_paper(paper)
    return topics


def check_paper(paper: dict) -> None:
    """Raise ValueError when a text is missing in one language or too long for the table."""
    for language, labels in DETAILS.items():
        for key in ("gap", *labels):
            if not paper[language].get(key, "").strip():
                raise ValueError(f"{paper['repository']}: '{key}' is empty in '{language}'")
        if len(paper[language]["gap"]) > LONGEST_GAP:
            raise ValueError(f"{paper['repository']}: 'gap' in '{language}' is longer than {LONGEST_GAP} characters")


def code_link(paper: dict) -> str:
    """Return the link to the repository with the code of one paper."""
    return f"**[{paper['repository']}]({ACCOUNT}/{paper['repository']})**"


def table_row(paper: dict, language: str) -> str:
    """Return the line of the table for one paper."""
    cells = (
        code_link(paper),
        f"[{paper['short_title']}]({ARXIV}/{paper['arxiv']})",
        f"{paper['metric']}<br>{paper['before']}&nbsp;→&nbsp;**{paper['after']}**",
        paper["authors_code"],
        paper["model"],
        paper[language]["gap"],
    )
    return f"| {' | '.join(cells)} |"


def foldout(paper: dict, language: str) -> str:
    """Return the part below the table that opens on a click."""
    paper_label = COLUMNS[language][1]
    source = f"{paper['title']} ([arXiv {paper['arxiv']}]({ARXIV}/{paper['arxiv']}))."
    lines = [f"> - **{paper_label}:** {source}"]
    lines += [f"> - **{label}:** {paper[language][key]}" for key, label in DETAILS[language].items()]
    summary = SUMMARY[language].format(paper["repository"])
    return "\n".join(["<details>", f"<summary>{summary}</summary>", "", *lines, "", "</details>"])


def topic_section(topic: dict, language: str) -> str:
    """Return the heading, the table and the foldouts of one topic."""
    head = f"| {' | '.join(COLUMNS[language])} |\n{'|---' * len(COLUMNS[language])}|"
    rows = [table_row(paper, language) for paper in topic["papers"]]
    foldouts = [foldout(paper, language) for paper in topic["papers"]]
    return "\n\n".join([f"## {topic['name']}", "\n".join([head, *rows]), *foldouts]) + "\n"


def build_page(topics: list[dict], language: str) -> str:
    """Return the whole page in one language."""
    text = (ROOT / "pages" / f"{language}.md").read_text(encoding="utf-8")
    if text.count(MARK) != 1:
        raise ValueError(f"pages/{language}.md must hold the line '{MARK.strip()}' once")
    return text.replace(MARK, "\n".join(topic_section(topic, language) for topic in topics))


def main() -> None:
    """Write the pages, or only compare them."""
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--card", action="store_true", help="draw assets/card.png again")
    parser.add_argument("--check", action="store_true", help="write nothing, fail when a page is out of date")
    options = parser.parse_args()

    topics = load_topics()
    pages = {ROOT / name: build_page(topics, language) for language, name in PAGES.items()}

    if options.check:
        stale = [path.name for path, text in pages.items() if path.read_text(encoding="utf-8") != text]
        if stale:
            sys.exit(f"out of date: {', '.join(stale)}. Run: python build.py")
        return
    for path, text in pages.items():
        path.write_text(text, encoding="utf-8")
    if options.card:
        draw_card(ROOT / "assets" / "card.png")


if __name__ == "__main__":
    main()
