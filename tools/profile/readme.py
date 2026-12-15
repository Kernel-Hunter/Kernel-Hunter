"""Writes README.md from data/*.json: the stacked SVG slices, their links and alt text.

Adapted from github.com/georgekobaidze/georgekobaidze (MIT, see LICENSE in this folder).
The images themselves come from render.py.
"""
import datetime
import html
import json
import pathlib

import render

HERE = pathlib.Path(__file__).resolve().parent
README = HERE.parent.parent / "README.md"
DATA = HERE / "data"
e = lambda s: html.escape(s, quote=True)


def days(n):
    return f"{n} day" if n == 1 else f"{n} days"


def stats_alt(d):
    since = datetime.date.fromisoformat(d["created_at"][:10])
    langs = sorted(d["languages"].items(), key=lambda kv: -kv[1])[:5]
    parts = [f'{d["stars"]} total stars',
             f'{d["contributions_year"]} contributions in {d["year"]}, {d["contributions_all"]} all time',
             f'{d["prs"]} pull requests ({d["prs_merged"]} merged)',
             f'current streak {days(d["streak_current"])}, longest {days(d["streak_longest"])}',
             f'{d["releases"]} releases', f'{d["forks"]} forks', f'{d["repo_count"]} public repos',
             f'member since {since:%B %Y}']
    return "Stats: " + "; ".join(parts) + ". Top languages: " + ", ".join(k for k, _ in langs) + "."


def city_alt(calendar):
    total = sum(n for _, n in calendar)
    busiest = max(calendar, key=lambda t: t[1]) if calendar else None
    text = (f"Contribution city: an isometric night skyline with one building per day of the last year. "
            f"{total:,} contributions")
    if busiest and busiest[1]:
        d = datetime.date.fromisoformat(busiest[0])
        text += f", busiest day {d:%B} {d.day} with {busiest[1]}"
    return text + "."


def img(src, width, alt, href=None):
    tag = f'<img src="./assets/{src}" width="{width}" align="top" alt="{e(alt)}">'
    return f'<a href="{e(href)}">{tag}</a>' if href else tag


def main():
    stats = json.loads((DATA / "stats.json").read_text())
    cal = json.loads((DATA / "calendar.json").read_text())
    pinned = render.project_cards(json.loads((DATA / "projects.json").read_text()))
    releases = json.loads((DATA / "releases.json").read_text())[:5]

    out = ['<p align="center">',
           img("header.svg", "100%", "Karim Masmoudi, software engineering student at MedTech, Tunisia. Systems, security "
               "and AI, from kernel modules to the browser. Open to internships, research and collaboration."),
           img("links.svg", "100%", "Links"),
           "".join(img(f"links/{k}.svg", "20%", label, url) for k, label, _, url in render.LINKS),
           img("stats.svg", "100%", stats_alt(stats)),
           img("contribution-city.svg", "100%", city_alt(cal)),
           img("projects.svg", "100%", "Projects")]
    for i in range(0, len(pinned), 2):
        out.append("".join(img(f"card-{p['slug']}.svg", "50%",
                               f"{p['name']}: {p['tag'].lower()}. {p['desc']} {p['stack'].replace(' · ', ', ')}.", p["url"])
                           for p in pinned[i:i + 2]))
    out.append(img("stack.svg", "100%", "Tech stack. " + " ".join(f"{c}: {', '.join(v)}." for c, v in render.STACK)))
    out.append(img("releases.svg", "100%", "Releases: latest releases on GitHub"))
    for i, r in enumerate(releases, 1):
        note = render.release_note(r)
        out.append(img(f"releases/release-{i}.svg", "100%",
                       f"{r['repo']} {r['tag']}, released {r['published_at'][:10]}" + (f": {note}" if note else ""), r["url"]))
    out += [img("releases/all.svg", "100%", "Browse every repository on GitHub",
                "https://github.com/Kernel-Hunter?tab=repositories"),
            img("footer.svg", "100%", "Connection closed."), "</p>"]
    README.write_text("\n".join(out) + "\n")
    print("README updated")


if __name__ == "__main__":
    main()
