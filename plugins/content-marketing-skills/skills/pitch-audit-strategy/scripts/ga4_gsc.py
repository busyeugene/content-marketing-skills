"""Reconcile a GA4 pages export and a Search Console pages export (same window, e.g. last 28 days).

Prints the five analyses a pitch audit rests on:
  1. Totals and sitewide CTR, with the CTR upside table.
  2. Clicks, impressions and key events by URL section.
  3. The CTR-leak list: high impressions, good position, below-average CTR.
  4. Search Console clicks against GA4 key events, by section, and the pages that convert.
  5. The twin-page test in real clicks (optional, from a CSV of URL pairs).

Usage:
  python ga4_gsc.py --ga4 ga4_pages.csv --gsc gsc_pages.csv --host https://www.example.com
        [--sections blog,docs,pricing] [--pairs pairs.csv] [--min-impr 3000] [--max-pos 12]

Both exports are read as UTF-8 (with or without BOM). Column names are matched loosely; if one is
missing the script stops and prints the columns it found. GSC exports that only carry
page/clicks/impressions/CTR/position work: GA4 figures then come from the GA4 file alone.
pairs.csv: two columns (url_a,url_b), no header needed.
"""
import argparse
import csv
import io
import sys
from collections import defaultdict
from urllib.parse import urlparse

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")

ALIASES = {
    "page": ["page", "top pages", "landing page", "page path and screen class", "page path",
             "page path + query string", "url", "address"],
    "clicks": ["clicks", "url clicks"],
    "impr": ["impressions"],
    "ctr": ["ctr", "url ctr"],
    "pos": ["position", "avg position", "average position"],
    "sessions": ["sessions"],
    "eng": ["engagement rate"],
    "ke": ["key events", "conversions"],
}


def num(v, default=0.0):
    v = str(v or "").replace(",", "").replace("%", "").strip()
    try:
        return float(v)
    except ValueError:
        return default


def load(path, need, optional):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit(f"{path}: no rows. An empty export is a failed export, not a site with no traffic.")
    cols = {c.strip().lower(): c for c in rows[0].keys() if c}
    found = {}
    for key in need + optional:
        for alias in ALIASES[key]:
            if alias in cols:
                found[key] = cols[alias]
                break
    missing = [k for k in need if k not in found]
    if missing:
        sys.exit(f"{path}: cannot find column(s) for {missing}. Columns present: {list(cols.values())}")
    return rows, found


def make_path(host):
    host_netloc = urlparse(host).netloc.lower() if host else ""

    def path(u):
        u = (u or "").strip()
        if u.startswith("http"):
            p = urlparse(u)
            if host_netloc and p.netloc.lower() != host_netloc:
                return "OTHER HOST: " + p.netloc
            u = p.path or "/"
        return u if u.startswith("/") else "/" + u

    return path


def make_section(named):
    def section(p):
        if p.startswith("OTHER HOST"):
            return p
        seg = p.strip("/").split("/")[0]
        if not seg:
            return "(homepage)"
        if named:
            return "/" + seg + "/" if seg in named else "other pages"
        return "/" + seg + "/"

    return section


def rule(title):
    print()
    print("=" * 92)
    print(title)
    print("=" * 92)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ga4", required=True)
    ap.add_argument("--gsc", required=True)
    ap.add_argument("--host", default="", help="the live canonical host, e.g. https://www.example.com")
    ap.add_argument("--sections", default="", help="comma-separated first path segments to report by name")
    ap.add_argument("--pairs", default="", help="CSV of twin URL pairs to compare in clicks")
    ap.add_argument("--min-impr", type=float, default=3000)
    ap.add_argument("--max-pos", type=float, default=12)
    a = ap.parse_args()

    path = make_path(a.host)
    section = make_section({s.strip().strip("/") for s in a.sections.split(",") if s.strip()})

    ga, gcols = load(a.ga4, ["page", "sessions"], ["eng", "ke"])
    gsc, scols = load(a.gsc, ["page", "clicks", "impr"], ["ctr", "pos"])

    for r in ga:
        r["p"] = path(r[gcols["page"]])
        r["s"] = num(r[gcols["sessions"]])
        r["e"] = num(r[gcols["eng"]]) if "eng" in gcols else 0.0
        r["k"] = num(r[gcols["ke"]]) if "ke" in gcols else 0.0
    for r in gsc:
        r["p"] = path(r[scols["page"]])
        r["c"] = num(r[scols["clicks"]])
        r["i"] = num(r[scols["impr"]])
        r["ctr"] = num(r[scols["ctr"]]) if "ctr" in scols else (r["c"] / r["i"] * 100 if r["i"] else 0)
        r["pos"] = num(r[scols["pos"]]) if "pos" in scols else 0.0

    other = sorted({r["p"] for r in gsc if r["p"].startswith("OTHER HOST")})
    if other:
        print(f"WARNING: {len(other)} Search Console host(s) differ from --host: {other[:5]}")
        print("         Check the export is the Domain property for the live host before quoting totals.")

    # ---- 1. totals ----
    rule("1. TOTALS (export window)")
    ga_tot = sum(r["s"] for r in ga)
    ga_ns = sum(r["s"] for r in ga if "(not set)" in r[gcols["page"]])
    ga_ke = sum(r["k"] for r in ga)
    clicks = sum(r["c"] for r in gsc)
    impr = sum(r["i"] for r in gsc)
    if impr == 0:
        sys.exit("Search Console export has 0 impressions: a failed export until proved otherwise.")
    site_ctr = clicks / impr * 100
    print(f"  GA4 sessions, all channels ............ {ga_tot:>12,.0f}")
    if ga_tot:
        print(f"    of which '(not set)' ................ {ga_ns:>12,.0f}  ({ga_ns / ga_tot * 100:.1f}%)")
    print(f"  GA4 key events ........................ {ga_ke:>12,.0f}" + ("" if "ke" in gcols else "  (no key events column)"))
    print(f"  Search Console clicks ................. {clicks:>12,.0f}")
    print(f"  Search Console impressions ............ {impr:>12,.0f}")
    print(f"  Sitewide CTR .......................... {site_ctr:>11.2f}%")
    print(f"  Pages with impressions but 0 clicks ... {sum(1 for r in gsc if r['i'] > 0 and r['c'] == 0):>12,}")
    print(f"  Monthly run rate (x30/28): clicks {clicks * 30 / 28:,.0f} | GA4 sessions {ga_tot * 30 / 28:,.0f}")
    print()
    print("  CTR upside on today's impressions (no new content):")
    for target in sorted({round(site_ctr * m, 2) for m in (1.25, 1.5, 2.0)}):
        print(f"    sitewide CTR {target:.2f}% -> {impr * target / 100:,.0f} clicks per window "
              f"(+{impr * target / 100 - clicks:,.0f})")

    # ---- 2. by section ----
    rule("2. SEARCH CONSOLE BY SECTION")
    sec = defaultdict(lambda: {"c": 0.0, "i": 0.0, "n": 0})
    for r in gsc:
        d = sec[section(r["p"])]
        d["c"] += r["c"]; d["i"] += r["i"]; d["n"] += 1
    print(f"  {'section':<30}{'pages':>7}{'clicks':>10}{'share':>8}{'impressions':>14}{'CTR':>8}")
    for s, d in sorted(sec.items(), key=lambda kv: -kv[1]["c"]):
        ctr = d["c"] / d["i"] * 100 if d["i"] else 0
        share = d["c"] / clicks * 100 if clicks else 0
        print(f"  {s[:30]:<30}{d['n']:>7,}{d['c']:>10,.0f}{share:>7.1f}%{d['i']:>14,.0f}{ctr:>7.2f}%")

    # ---- 3. CTR leaks ----
    rule(f"3. CTR LEAKS: >= {a.min_impr:,.0f} impressions, position <= {a.max_pos:g}, CTR below sitewide {site_ctr:.2f}%")
    if "pos" not in scols:
        print("  No position column in the export: cannot build the leak list.")
    else:
        cand = [r for r in gsc if r["i"] >= a.min_impr and 0 < r["pos"] <= a.max_pos and r["ctr"] < site_ctr]
        cand.sort(key=lambda r: -r["i"])
        lost = sum(r["i"] * (site_ctr - r["ctr"]) / 100 for r in cand)
        print(f"  {len(cand)} pages | {sum(r['i'] for r in cand):,.0f} impressions | "
              f"~{lost:,.0f} clicks per window below the sitewide CTR")
        print(f"  {'impr':>10}{'clicks':>8}{'CTR':>8}{'pos':>6}  page")
        for r in cand[:25]:
            print(f"  {r['i']:>10,.0f}{r['c']:>8,.0f}{r['ctr']:>7.2f}%{r['pos']:>6.1f}  {r['p'][:70]}")

    # ---- 4. clicks vs conversions ----
    rule("4. CLICKS vs KEY EVENTS BY SECTION (where traffic lands vs where leads come from)")
    if "ke" not in gcols:
        print("  No key events column in the GA4 export: ask for one. This is the most useful table.")
    else:
        ke_sec = defaultdict(lambda: {"s": 0.0, "k": 0.0})
        for r in ga:
            if "(not set)" in r[gcols["page"]]:
                continue
            d = ke_sec[section(r["p"])]
            d["s"] += r["s"]; d["k"] += r["k"]
        ke_tot = sum(d["k"] for d in ke_sec.values())
        print(f"  {'section':<30}{'click share':>12}{'sessions':>10}{'key events':>12}{'KE share':>10}")
        for s in sorted(set(sec) | set(ke_sec), key=lambda s: -(sec[s]["c"] if s in sec else 0)):
            cs = sec[s]["c"] / clicks * 100 if s in sec and clicks else 0
            d = ke_sec.get(s, {"s": 0, "k": 0})
            ks = d["k"] / ke_tot * 100 if ke_tot else 0
            print(f"  {s[:30]:<30}{cs:>11.1f}%{d['s']:>10,.0f}{d['k']:>12,.0f}{ks:>9.1f}%")
        print()
        conv = sorted([r for r in ga if r["k"] > 0 and "(not set)" not in r[gcols["page"]]], key=lambda r: -r["k"])
        print(f"  {len(conv)} pages produce key events. Top 20:")
        print(f"  {'key ev':>8}{'sessions':>10}{'per 100':>9}  page")
        for r in conv[:20]:
            per = r["k"] / r["s"] * 100 if r["s"] else 0
            print(f"  {r['k']:>8,.0f}{r['s']:>10,.0f}{per:>9.1f}  {r['p'][:70]}")

    # ---- 5. twin pages ----
    if a.pairs:
        rule("5. TWIN PAGES IN REAL CLICKS")
        gs = {r["p"]: r for r in gsc}
        with open(a.pairs, encoding="utf-8-sig", newline="") as f:
            pairs = [row[:2] for row in csv.reader(f) if len(row) >= 2 and row[0].strip()]
        print(f"  {'page A':<44}{'clk':>6}{'impr':>9}   {'page B':<44}{'clk':>6}{'impr':>9}")
        for x, y in pairs:
            px, py = path(x), path(y)
            rx, ry = gs.get(px), gs.get(py)
            print(f"  {px[:44]:<44}{(rx['c'] if rx else 0):>6,.0f}{(rx['i'] if rx else 0):>9,.0f}   "
                  f"{py[:44]:<44}{(ry['c'] if ry else 0):>6,.0f}{(ry['i'] if ry else 0):>9,.0f}")


if __name__ == "__main__":
    main()
