"""Draw the picture at the top of the page. The pattern follows from the title: same title, same picture."""

import hashlib
import subprocess
import tempfile
from html import escape
from pathlib import Path

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
TITLE = "Papers Rebuilt"
SUBTITLE = ("AI papers in code, with what matched the", "paper and what did not")
AUTHOR = "Unofficial implementations by tryumanshow"
WIDTH, HEIGHT, PATTERN_LEFT, TILE = 1280, 640, 720, 80
INK, PAPER, GREY = "#15202B", "#F4F6F8", "#52606D"
ACCENTS = ("#D9482B", "#C77700", "#2E8B57", "#0E8C8C", "#2F6FDE", "#6A5AE0", "#B0409A", "#C2334D")
ACCENT_BELOW = 56  # of 256: about one tile in five has the accent colour
TITLE_Y = 286  # the title block sits in the middle, above the author at the bottom


def pattern(seed_text: str) -> str:
    """Return the tiles of arcs as SVG, read from the hash of the text."""
    seed = hashlib.sha256(seed_text.encode()).digest()
    accent = ACCENTS[seed[0] % len(ACCENTS)]
    arcs = "".join(f'<circle cx="{c}" cy="{c}" r="{r}"/>' for c in (0, TILE) for r in (24, 40, 56))
    columns = (WIDTH - PATTERN_LEFT) // TILE
    tiles = []
    for index in range(columns * (HEIGHT // TILE)):
        turn, colour = hashlib.sha256(seed + bytes([index])).digest()[:2]
        x, y = PATTERN_LEFT + index % columns * TILE, index // columns * TILE
        fill = accent if colour < ACCENT_BELOW else INK
        tiles.append(
            f'<g transform="translate({x} {y}) rotate({90 * (turn % 2)} {TILE // 2} {TILE // 2})" clip-path="url(#tile)">'
            f'<rect width="{TILE}" height="{TILE}" fill="{fill}"/>'
            f'<g fill="none" stroke="{PAPER}" stroke-width="7">{arcs}</g></g>'
        )
    return "".join(tiles)


def card_svg() -> str:
    """Return the card as SVG: title, description and author. It names no paper, so a new paper needs no new card."""

    def text(y: int, size: int, weight: int, line: str, colour: str = INK) -> str:
        return f'<text x="64" y="{y}" font-size="{size}" font-weight="{weight}" fill="{colour}">{escape(line)}</text>'

    tiles = pattern(f"{TITLE}: {' '.join(SUBTITLE)}")
    lines = [text(TITLE_Y, 76, 700, TITLE)]
    lines += [text(TITLE_Y + 58 + 40 * i, 28, 500, line, GREY) for i, line in enumerate(SUBTITLE)]
    lines.append(text(576, 24, 600, AUTHOR))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" font-family="Avenir Next">'
        f'<defs><clipPath id="tile"><rect width="{TILE}" height="{TILE}"/></clipPath></defs>'
        f'<rect width="{WIDTH}" height="{HEIGHT}" fill="{PAPER}"/>'
        f"{tiles}{''.join(lines)}</svg>"
    )


def draw_card(target: Path) -> None:
    """Write the card as PNG, drawn by Google Chrome."""
    with tempfile.TemporaryDirectory() as folder:
        source = Path(folder, "card.svg")
        source.write_text(card_svg(), encoding="utf-8")
        subprocess.run(
            [CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={folder}/profile",
             f"--window-size={WIDTH},{HEIGHT}", f"--screenshot={target.resolve()}", source.as_uri()],
            check=True, capture_output=True, timeout=60,
        )  # fmt: skip
