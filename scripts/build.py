#!/usr/bin/env python3
"""Draws the profile visuals from public GitHub data. Standard library only.

  GITHUB_TOKEN=... python3 scripts/build.py

Edit scripts/quests.json to change the roadmap. States: done, now, next.
"""
import datetime as dt
import json
import os
import re
import urllib.request
from html import escape
from pathlib import Path

USER = "gourab026"
HALF = 410  # two roadmap pictures sit side by side on a desktop and stack on a phone
PAIR = 300  # two of these and the press badge share the stats row
STATES = {"done": "done", "now": "in progress", "next": "next"}
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
THEMES = {
    "light": {"ink": "#161616", "sub": "#525252", "line": "#e0e0e0", "empty": "#ebedf0", "accent": "#0f62fe",
              "body": "#ffffff", "ramp": ["#78a9ff", "#0f62fe", "#002d9c", "#001141"]},
    "dark": {"ink": "#f4f4f4", "sub": "#a8a8a8", "line": "#30363d", "empty": "#1c2129", "accent": "#4589ff",
             "body": "#0d1117", "ramp": ["#0043ce", "#4589ff", "#a6c8ff", "#edf5ff"]},
}
LEVELS = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]


def gql(query, **variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        json.dumps({"query": query, "variables": variables}).encode(),
        {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"], "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as res:
        body = json.load(res)
    if body.get("errors"):
        raise SystemExit(body["errors"])
    return body["data"]


def fetch():
    user = gql("""query($u:String!){user(login:$u){
      contributionsCollection{contributionCalendar{totalContributions
        weeks{contributionDays{date contributionCount contributionLevel weekday}}}}
      repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC){
        nodes{stargazerCount releases{totalCount}}}}}""", u=USER)["user"]
    calendar = user["contributionsCollection"]["contributionCalendar"]
    best = run = 0
    for week in calendar["weeks"]:
        for day in week["contributionDays"]:
            run = run + 1 if day["contributionCount"] else 0
            best = max(best, run)
    repos = user["repositories"]["nodes"]
    return {"weeks": calendar["weeks"], "year": calendar["totalContributions"], "streak": best,
            "releases": sum(r["releases"]["totalCount"] for r in repos),
            "stars": sum(r["stargazerCount"] for r in repos)}


def svg(w, h, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="{FONT}"><style>{css}</style>{body}</svg>\n')


def text(x, y, value, size, fill, weight=400):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(str(value))}</text>'


def robot(t):
    """A front view of the four-legged robot, 64 x 40, feet on y = 40."""
    def leg(cls, d, width, colour):
        return (f'<path class="{cls}" d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" '
                'stroke-linejoin="round"/>')
    return (leg("l b", "M24 15H14V34", 4, t["sub"]) + leg("r a", "M40 15H50V34", 4, t["sub"])
            + leg("l a", "M22 22H7L5 40", 5, t["ink"]) + leg("r b", "M42 22H57L59 40", 5, t["ink"])
            + f'<g class="bob"><rect x="18.5" y="3.5" width="27" height="25" rx="3" fill="{t["body"]}" '
              f'stroke="{t["ink"]}" stroke-width="2.5"/>'
              f'<rect x="23.5" y="10" width="17" height="10" rx="1" fill="{t["ink"]}"/>'
              f'<rect x="27" y="12.5" width="3" height="5" fill="{t["eye"]}"/>'
              f'<rect x="34" y="12.5" width="3" height="5" fill="{t["eye"]}"/></g>')


def walk(data, t):
    weeks, width = data["weeks"], 846
    pitch = width / len(weeks)
    cell = round(pitch * 0.82, 2)
    top, seconds, far = 44, 14, width - 64
    height = round(top + pitch * 7 + 20, 1)
    t = {**t, "eye": "#78a9ff" if t["ink"] == "#161616" else "#0f62fe"}
    out, month, last = [], None, -99
    for i, week in enumerate(weeks):
        x = round(i * pitch, 2)
        delay = round(max(0, min(1, (x - 32) / far)) * seconds, 2)
        cells = ""
        for day in week["contributionDays"]:
            n = LEVELS.index(day["contributionLevel"])
            fill = t["ramp"][n - 1] if n else t["empty"]
            cells += (f'<rect x="{x}" y="{round(top + day["weekday"] * pitch, 2)}" width="{cell}" height="{cell}" '
                      f'rx="1.5" fill="{fill}"/>')
        out.append(f'<g class="w" style="animation-delay:{delay}s">{cells}</g>')
        first = dt.date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != month and i - last > 2 and i < len(weeks) - 2:
            if month is not None or first.day <= 7:
                out.append(text(x, height - 4, first.strftime("%b"), 12, t["sub"]))
                last = i
        month = first.month
    css = (f'.w{{animation:lit .5s ease-out both}}.bot{{transform:translateX({far}px);'
           f'animation:go {seconds}s linear infinite alternate}}'
           '.l,.r{animation-duration:.56s;animation-iteration-count:infinite;animation-timing-function:ease-in-out}'
           '.l{animation-name:sl;transform-origin:21px 22px}.r{animation-name:sr;transform-origin:43px 22px}'
           '.b{animation-delay:-.28s}.bob{animation:bob .28s ease-in-out infinite alternate}'
           '@keyframes lit{from{opacity:.45}}'
           f'@keyframes go{{from{{transform:translateX(0)}}to{{transform:translateX({far}px)}}}}'
           '@keyframes sl{0%,50%,100%{transform:rotate(0)}25%{transform:rotate(14deg)}}'
           '@keyframes sr{0%,50%,100%{transform:rotate(0)}25%{transform:rotate(-14deg)}}'
           '@keyframes bob{to{transform:translateY(1px)}}'
           '@media (prefers-reduced-motion:reduce){*{animation:none!important}}')
    return svg(width, height, css, "".join(out) + f'<g class="bot">{robot(t)}</g>')


def figures(items, t):
    return svg(PAIR, 82, "", "".join(
        text(x, 28, value, 28, t["ink"], 600) + text(x, 51, a, 14, t["sub"]) + text(x, 70, b, 14, t["sub"])
        for x, (value, a, b) in zip((0, PAIR // 2), items)))


def quests(items, t, last):
    """Up to three steps. The line runs off the right edge when more steps follow."""
    body, step = "", 137
    for i, q in enumerate(items):
        x, y = 10 + i * step, 12
        if not (last and i == len(items) - 1):
            colour = t["accent"] if q["state"] == "done" else t["line"]
            end = min(x + step - 14, HALF)
            body += f'<path d="M{x + 14} {y}H{end}" stroke="{colour}" stroke-width="2"/>'
        if q["state"] == "done":
            body += (f'<circle cx="{x}" cy="{y}" r="9" fill="{t["accent"]}"/>'
                     f'<path d="M{x - 4} {y}l3 3 5-6" fill="none" stroke="{t["body"]}" stroke-width="2"/>')
        elif q["state"] == "now":
            body += (f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{t["accent"]}" stroke-width="2"/>'
                     f'<circle cx="{x}" cy="{y}" r="3.5" fill="{t["accent"]}"/>')
        else:
            body += f'<circle cx="{x}" cy="{y}" r="8" fill="none" stroke="{t["sub"]}" stroke-width="1.5"/>'
        body += text(x - 9, 46, q["title"], 15, t["ink"], 600) + text(x - 9, 65, q["note"], 13, t["sub"])
    return svg(HALF, 76, "", body)


def main():
    data = fetch()
    items = json.loads((ROOT / "scripts/quests.json").read_text())
    if len(items) > 6:
        raise SystemExit("quests.json holds at most 6 steps: the README shows two pictures of three")
    OUT.mkdir(exist_ok=True)
    numbers = [(f'{data["year"]:,}', "contributions", "past year"), (data["streak"], "days in a row", "best streak"),
               (data["releases"], "public", "releases"), (data["stars"], "stars", "earned")]
    for theme, t in THEMES.items():
        for name, picture in {"walk": walk(data, t), "figures-1": figures(numbers[:2], t), "figures-2": figures(numbers[2:], t),
                              "quests-1": quests(items[:3], t, len(items) <= 3),
                              "quests-2": quests(items[3:], t, True)}.items():
            (OUT / f"{name}-{theme}.svg").write_text(picture)

    def steps(part):
        return "Roadmap: " + " ".join(f'{q["title"]}, {STATES[q["state"]]}. {q["note"]}.' for q in part)
    alt = {"figures-1": f'{data["year"]:,} contributions in the past year, best streak {data["streak"]} days',
           "figures-2": f'{data["releases"]} public releases, {data["stars"]} stars',
           "quests-1": steps(items[:3]), "quests-2": steps(items[3:])}
    readme = ROOT / "README.md"
    page = readme.read_text()
    for name, words in alt.items():  # screen readers get the same numbers as the pictures
        page = re.sub(rf'(src="assets/{name}-light\.svg" alt=")[^"]*', lambda m: m[1] + escape(words), page)
    readme.write_text(page)
    print({k: v for k, v in data.items() if k != "weeks"})


if __name__ == "__main__":
    main()
