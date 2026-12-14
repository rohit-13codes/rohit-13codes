"""Generate dark_mode.svg and light_mode.svg neofetch-style GitHub profile cards."""

from __future__ import annotations

import html
import json
import urllib.request
from pathlib import Path

USERNAME = "rohit-13codes"
ROOT = Path(__file__).resolve().parent

ASCII_ART = [
    r"          .:oshdmMMMMmdhso:.          ",
    r"       ./dMMMMMMMMMMMMMMMMMMd/.       ",
    r"      +mMMMMMMmyo+//+oymMMMMMMm+      ",
    r"     sMMMMMmo.          .omMMMMMs     ",
    r"    +MMMMMy`    .----.    `yMMMMM+    ",
    r"   .MMMMMy    /dMMMMMMd/    yMMMMM.   ",
    r"   :MMMMM-   +MMMMMMMMMM+   -MMMMM:   ",
    r"   :MMMMM-   mMMMMMMMMMMm   -MMMMM:   ",
    r"   .MMMMMy   `yMMMMMMMMMMh`  yMMMMM.  ",
    r"    +MMMMMy`   -ohdmmdho-   `yMMMMM+  ",
    r"     sMMMMMmo.            .omMMMMMs   ",
    r"      +mMMMMMMmyo++//++oymMMMMMMm+    ",
    r"       `:yNMMMMMMMMMMMMMMMMMMNy:`     ",
    r"          `-/oshdmmmmddhso/-`         ",
    r"                                      ",
    r"      ____   ___  _   _ ___ _____     ",
    r"     |  _ \ / _ \| | | |_ _|_   _|    ",
    r"     | |_) | | | | |_| || |  | |      ",
    r"     |  _ <| |_| |  _  || |  | |      ",
    r"     |_| \_\\___/|_| |_|___| |_|      ",
    r"         < rohit-13codes />           ",
]


def fetch_github_stats(username: str) -> dict[str, int]:
    headers = {"User-Agent": f"{username}-profile-updater"}
    try:
        req = urllib.request.Request(f"https://api.github.com/users/{username}", headers=headers)
        user_data = json.loads(urllib.request.urlopen(req, timeout=10).read().decode("utf-8"))
        req_r = urllib.request.Request(
            f"https://api.github.com/users/{username}/repos?per_page=100", headers=headers
        )
        repos_data = json.loads(urllib.request.urlopen(req_r, timeout=10).read().decode("utf-8"))
        stars = sum(int(r.get("stargazers_count", 0)) for r in repos_data)
        return {
            "public_repos": int(user_data.get("public_repos", 0)),
            "followers": int(user_data.get("followers", 0)),
            "stars": stars,
        }
    except Exception:
        return {"public_repos": 3, "followers": 0, "stars": 0}


def dotted_line(key: str, val: str, total_width: int = 58) -> tuple[str, str, str]:
    """Return (prefix_key, dots, value) padded cleanly to total_width."""
    prefix = f". {key}: "
    dots_len = max(2, total_width - len(prefix) - len(val) - 1)
    dots = "." * dots_len + " "
    return prefix, dots, val


def build_svg(theme: str, stats: dict[str, int]) -> str:
    if theme == "dark":
        bg = "#161b22"
        border = "#30363d"
        art_color = "#79c0ff"
        header_color = "#f0f6fc"
        key_color = "#ffa657"
        dot_color = "#484f58"
        val_color = "#79c0ff"
        green = "#3fb950"
        accent = "#d2a8ff"
    else:
        bg = "#ffffff"
        border = "#d0d7de"
        art_color = "#0969da"
        header_color = "#1f2328"
        key_color = "#bc4c00"
        dot_color = "#8c959f"
        val_color = "#0550ae"
        green = "#1a7f37"
        accent = "#8250df"

    info_rows: list[tuple[str, str, str]] = [
        ("header", "rohit@13codes ", "-" * 44),
        ("kv", "OS", "Windows 11, Linux, Browser WebRTC"),
        ("kv", "Host", "Full-Stack + Data Science + ML"),
        ("kv", "Kernel", "WebRTC, STUN/TURN, FastAPI, PostgreSQL"),
        ("kv", "IDE", "VS Code, Antigravity, Jupyter"),
        ("spacer", "", ""),
        ("kv", "Languages.Code", "TypeScript, Python, JavaScript, SQL"),
        ("kv", "Frameworks.Web", "React 19, Vite, Node.js, Express, ws"),
        ("kv", "Frameworks.ML", "Scikit-learn, Pandas, NumPy, FastAPI"),
        ("kv", "Testing.QA", "Vitest, Playwright, pytest, Supertest"),
        ("spacer", "", ""),
        ("kv", "Project.P2P", "PeerLink- (WebRTC + ML Analytics)"),
        ("kv", "Project.BI", "pharma-intelligence-platform"),
        ("spacer", "", ""),
        ("header", "- Contact ", "-" * 48),
        ("kv", "GitHub", "github.com/rohit-13codes"),
        ("kv", "Email", "kalavalarohit13@gmail.com"),
        ("spacer", "", ""),
        ("header", "- GitHub Stats ", "-" * 43),
        (
            "stats",
            f"Public Repos: {stats['public_repos']}  |  Followers: {stats['followers']}  |  Stars: {stats['stars']}",
            "MIT Open Source",
        ),
    ]

    art_x = 28
    info_x = 375
    start_y = 48
    line_h = 22

    art_elems: list[str] = []
    for idx, line in enumerate(ASCII_ART):
        y = start_y + idx * line_h
        art_elems.append(
            f'<text x="{art_x}" y="{y}" fill="{art_color}" font-size="13.5" xml:space="preserve">{html.escape(line)}</text>'
        )

    info_elems: list[str] = []
    for idx, (kind, left, right) in enumerate(info_rows):
        y = start_y + idx * line_h
        if kind == "spacer":
            continue
        if kind == "header":
            info_elems.append(
                f'<text x="{info_x}" y="{y}" font-size="13.5" xml:space="preserve">'
                f'<tspan fill="{header_color}" font-weight="bold">{html.escape(left)}</tspan>'
                f'<tspan fill="{dot_color}">{html.escape(right)}</tspan></text>'
            )
        elif kind == "stats":
            info_elems.append(
                f'<text x="{info_x}" y="{y}" font-size="13.5" xml:space="preserve">'
                f'<tspan fill="{green}" font-weight="bold">{html.escape(left)}</tspan>'
                f'<tspan fill="{dot_color}">   ·   </tspan>'
                f'<tspan fill="{accent}">{html.escape(right)}</tspan></text>'
            )
        else:
            p_key, dots, p_val = dotted_line(left, right, total_width=62)
            info_elems.append(
                f'<text x="{info_x}" y="{y}" font-size="13.5" xml:space="preserve">'
                f'<tspan fill="{key_color}">{html.escape(p_key)}</tspan>'
                f'<tspan fill="{dot_color}">{html.escape(dots)}</tspan>'
                f'<tspan fill="{val_color}">{html.escape(p_val)}</tspan></text>'
            )

    height = max(len(ASCII_ART), len(info_rows)) * line_h + 62
    width = 980

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    text {{
      font-family: "Cascadia Code", "JetBrains Mono", "Fira Code", Consolas, "Courier New", monospace;
    }}
  </style>
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="12" fill="{bg}" stroke="{border}" stroke-width="1.5"/>
  {"".join(art_elems)}
  {"".join(info_elems)}
</svg>
"""


def main() -> None:
    stats = fetch_github_stats(USERNAME)
    (ROOT / "dark_mode.svg").write_text(build_svg("dark", stats), encoding="utf-8")
    (ROOT / "light_mode.svg").write_text(build_svg("light", stats), encoding="utf-8")
    print(f"Generated SVGs for {USERNAME} with stats={stats}")


if __name__ == "__main__":
    main()
