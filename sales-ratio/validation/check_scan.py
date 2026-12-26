"""Recompute the group scan (Step 7, "What stands out") without the tool's code.

    python3 check_scan.py sales.csv manifest.json

The CSV is the file that was loaded and the manifest is the one saved from
Step 9 on the same run, with no time adjustment and no trimming. Column names
come from the manifest. Needs pandas and scipy. No sales data is stored here.
"""
import json
import re
import sys

import numpy as np
import pandas as pd
from scipy.stats import norm, rankdata

FDR, SPREAD, MIN_BINS, FIT = 0.05, 5, 4, 0.8


def bh(ps, q=FDR):
    ps = np.asarray(ps, float)
    if not len(ps):
        return np.zeros(0, bool)
    order = np.argsort(ps, kind="stable")
    ok = np.nonzero(ps[order] <= q * np.arange(1, len(ps) + 1) / len(ps))[0]
    out = np.zeros(len(ps), bool)
    if len(ok):
        out[order[: ok[-1] + 1]] = True
    return out


def isotonic(v, w, up):
    s = 1 if up else -1
    v = np.asarray(v, float) * s
    w = np.asarray(w, float)
    n = len(v)
    cs, cw = np.r_[0, np.cumsum(v * w)], np.r_[0, np.cumsum(w)]
    avg = lambda a, b: (cs[b + 1] - cs[a]) / (cw[b + 1] - cw[a])
    # Min-max formula, not the pooling loop the tool uses.
    return s * np.array([max(min(avg(a, b) for b in range(i, n)) for a in range(i + 1)) for i in range(n)])


def bands(v, edges):
    return pd.Series(np.digitize(v, edges), index=v.index).where(v.notna() & (v >= 0))


def groupings(d, m):
    """Series of group code per grouping; ordered ones hold a sortable number."""
    num = lambda k: pd.to_numeric(d[m[k]].astype(str).str.replace(r"[,\s%]", "", regex=True), errors="coerce")
    code = lambda k: d[m[k]].astype(str).str.strip().where(d[m[k]].notna() & (d[m[k]].astype(str).str.strip() != ""))
    out = {}
    for k in ("neighborhood", "dor_use", "land_table"):
        if m.get(k):
            out[k] = (code(k), False)
    if m.get("year_built"):
        y = num("year_built")
        y = y.where((y >= 1700) & (y <= 2100))
        out["year_built"] = ((np.floor(y / 10) * 10).where(~(y < 1950), 0).where(y.notna()), True)
    if m.get("gla"):
        g = num("gla")
        out["gla"] = (np.floor(g / 400).where(g >= 0), True)
    if m.get("acreage"):
        out["acreage"] = (bands(num("acreage"), [0.25, 0.5, 1, 5, 10]), True)
    if m.get("effective_age"):
        out["effective_age"] = (bands(num("effective_age"), [10, 25, 50, 75]), True)
    for k in ("quality", "condition"):
        if m.get(k):
            c = code(k)
            u = c.dropna().unique()
            if len(u) and all(re.fullmatch(r"-?\d+(\.\d+)?[+-]?", x) for x in u):
                val = lambda x: float(x.rstrip("+-")) + (0.1 if x.endswith("+") else -0.1 if x.endswith("-") else 0)
                out[k] = (c.map(val, na_action="ignore").astype(float), True)
            else:
                out[k] = (c, False)
    return out


def scan(r, groups, nbr=None, min_n=30, gap=3):
    """Return (every group compared, every ordered grouping tested)."""
    r = np.asarray(r, float)
    N, M = len(r), np.median(r)
    above = r > M
    B, ranks = above.sum(), rankdata(r)
    rel, rel_all = None, None
    if nbr is not None:
        s = pd.Series(r).groupby(np.asarray(nbr, object)).agg(["median", "size"])
        s = s[s["size"] >= 5]["median"]
        if len(s) > 1:
            rel = r / pd.Series(nbr).map(s).to_numpy(float)
            rel_all = np.nanmedian(rel)
    G, T = [], []
    for key, (lab, ordered) in groups.items():
        lab = pd.Series(lab).reset_index(drop=True)
        if lab.nunique() < 2:
            continue
        rows = []
        for g, idx in lab.groupby(lab, sort=True).groups.items():
            i = np.asarray(idx)
            n = len(i)
            if n < min_n or N - n < min_n:
                continue
            v = n * (N - n) * B * (N - B) / (N * N * (N - 1))
            z = (abs(above[i].sum() - n * B / N) - 0.5) / np.sqrt(v)
            q = None
            if rel is not None and key != "neighborhood":
                x = rel[i][~np.isnan(rel[i])]
                if len(x) >= max(10, n / 2):
                    q = 100 * (np.median(x) / rel_all - 1)
            med = np.median(r[i])
            rows.append(dict(field=key, group=g, n=n, median=med, diff=100 * (med / M - 1), p=min(1, 2 * norm.sf(max(z, 0))), inner=q, i=i))
        G += rows
        if ordered and len(rows) >= MIN_BINS:
            x = rankdata(np.concatenate([np.full(a["n"], j) for j, a in enumerate(rows)]))
            y = ranks[np.concatenate([a["i"] for a in rows])]
            rho = np.corrcoef(x, y)[0, 1]
            m, w = np.array([a["median"] for a in rows]), np.array([a["n"] for a in rows], float)
            f = isotonic(m, w, rho >= 0)
            c = np.average(m, weights=w)
            r2 = 1 - (w * (m - f) ** 2).sum() / (w * (m - c) ** 2).sum()
            T.append(dict(field=key, rho=rho, p=2 * norm.sf(abs(rho) * np.sqrt(len(x) - 1)), spread=100 * (f[-1] - f[0]) / M, r2=r2))
    for a, h in zip(G, bh([a["p"] for a in G])):
        a["flag"] = bool(h and abs(a["diff"]) >= gap)
    for t, h in zip(T, bh([t["p"] for t in T])):
        t["flag"] = bool(h and t["r2"] >= FIT and abs(t["spread"]) >= SPREAD)
    return G, T


def main(csv, manifest):
    man = json.load(open(manifest))
    m, tool = man["config"]["mapping"], man["results"]["groupScan"]
    d = pd.read_csv(csv, dtype=str)
    money = lambda c: pd.to_numeric(d[c].str.replace(r"[$,\s]", "", regex=True), errors="coerce")
    ratio = money(m["total_av"]) / money(m["sale_price"])
    d, ratio = d[ratio > 0].reset_index(drop=True), ratio[ratio > 0].to_numpy()
    if len(d) != man["input"]["rowsAnalyzed"]:
        sys.exit(f"{len(d)} usable rows here, {man['input']['rowsAnalyzed']} in the tool")
    g = groupings(d, m)
    G, T = scan(ratio, g, g["neighborhood"][0] if "neighborhood" in g else None, tool["minSales"], tool["minGapPct"])
    print("groups compared", len(G), "tool", tool["groupsCompared"])
    pats = {t["field"]: t for t in T if t["flag"]}
    mine = sorted((a["n"], round(a["median"], 6), round(a["diff"], 4), None if a["inner"] is None else round(a["inner"], 4)) for a in G if a["flag"] and a["field"] not in pats)
    theirs = sorted((x["n"], x["median"], x["diffPct"], x["insideNeighborhoodsPct"]) for x in tool["groups"])
    extra = [x for x in theirs if not any(x[0] == y[0] and all(abs((p or 0) - (q or 0)) < 1.1e-4 for p, q in zip(x[1:], y[1:])) for y in mine)]
    print("groups that stand out", len(mine), "tool", len(theirs), "in the tool only", extra)
    print("patterns", sorted((round(t["spread"], 3), round(t["rho"], 4)) for t in pats.values()), "tool", sorted((round(x["spreadPct"], 3), round(x["rho"], 4)) for x in tool["patterns"]))
    return not extra and len(G) == tool["groupsCompared"] and len(pats) == len(tool["patterns"])


if __name__ == "__main__":
    print("MATCH" if main(*sys.argv[1:3]) else "DIFFERENT")
