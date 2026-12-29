"""Draws the four charts in the README from the CSV files in data/.

Run from the repo folder:  python charts/make_charts.py
Needs only Python 3, no extra packages.
"""
import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN, SECOND = "#7C6CFF", "#E76624"
WIDTH, LEFT = 800, 30


def rows(name):
    with open(ROOT / "data" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def text(x, y, s, kind="", anchor="start"):
    return f'<text x="{x:g}" y="{y:g}" class="{kind}" text-anchor="{anchor}">{escape(s)}</text>'


def rect(x, y, w, h, colour):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:.1f}" height="{h:.1f}" rx="3" fill="{colour}"/>'


def save(name, height, title, source, marks):
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" role="img" aria-label="{escape(title)}">',
        "<style>text{font:15px -apple-system,'Segoe UI',Helvetica,Arial,sans-serif;fill:#F0EDE6}"
        ".t{font-size:19px;font-weight:600}.v{font-size:18px;font-weight:600}.s{font-size:13px;fill:#A9A6B0}</style>",
        f'<rect width="{WIDTH}" height="{height}" rx="6" fill="#0A0A0F"/>',
        text(LEFT, 42, title, "t"), *marks, text(LEFT, height - 22, source, "s"), "</svg>",
    ]
    (ROOT / "charts" / name).write_text("\n".join(svg) + "\n", encoding="utf-8")


def losses():
    marks, base = [], 290
    for i, r in enumerate(rows("fbi_tech_support_losses.csv")):
        billions, x = int(r["losses_usd"]) / 1e9, 155 + i * 245
        h = billions * 85
        marks += [rect(x - 32, base - h, 64, h, MAIN),
                  text(x, base - h - 11, f"${billions:.2f}bn", "v", "middle"),
                  text(x, base + 25, r["year"], "", "middle")]
    save("1_losses.svg", 370, "Money lost to fake tech and customer support, reported to the FBI",
         "Source: FBI IC3 Annual Report 2025. All such scams, not only those that start with an AI answer.", marks)


def bars(data, out, label, columns, title, source, x0, scale, legend=()):
    marks, y = [], 72
    for i, (name, colour) in enumerate(legend):
        marks += [rect(LEFT + i * 130, y, 13, 13, colour), text(LEFT + 20 + i * 130, y + 12, name)]
        y = 72 if i + 1 < len(legend) else 104
    for r in data:
        marks.append(text(x0 - 12, y + 11 * len(columns) + 2, r[label], "", "end"))
        for key, colour in columns:
            value = float(r[key])
            marks += [rect(x0, y, value * scale, 17, colour), text(x0 + value * scale + 9, y + 14, f"{value:g}%")]
            y += 21
        y += 9
    save(out, y + 45, title, source, marks)


if __name__ == "__main__":
    losses()
    bars(rows("pew_link_clicks.csv"), "2_link_clicks.svg", "what", [("share_of_visits_pct", MAIN)],
         "Few people open the source behind an AI summary",
         "Source: Pew Research Center, July 2025. 68,879 Google searches by 900 US adults, March 2025.", 370, 24)
    bars(rows("searchgeo_attack_success.csv"), "3_attack_success.svg", "model", [("attack_success_pct", MAIN)],
         "How often planted web pages steered the AI's recommendation",
         "Source: SearchGEO, arXiv 2606.16821. Average 13.4%. Saved search results, not phone numbers.", 190, 17)
    bars(rows("searchgeo_warning_prompt.csv"), "4_warning_prompt.svg", "model",
         [("no_defence_pct", SECOND), ("warning_prompt_pct", MAIN)],
         "A warning in the prompt helps, but it does not close the gap",
         "Source: SearchGEO, arXiv 2606.16821. Share of attacks that worked.", 190, 17,
         legend=[("No defence", SECOND), ("With a warning prompt", MAIN)])
    print("Four charts written to charts/")
