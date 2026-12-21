"""Builds the two made up sample files that load from Step 1 of the tool.

No parcel, sale, neighborhood, or owner here is real. Prices come from a simple
market, and assessed values come from a simple cost model that gets a few things
wrong on purpose, for reasons that happen in real offices.

What is off, in both files:
  * Split entry and tri level homes, built mostly from the mid 1960s to the mid
    1980s. Buyers pay less for them; the cost model does not know that. They run
    high. Ramblers from the same years are fine, so the decade looks high only
    because of its house styles.
  * The low end runs high, because depreciation stops too soon on small, worn
    houses. The top end runs low, because the model misses what buyers pay for
    views and custom work. The middle is flat. Regressive, not a straight line.
  * A few neighborhoods whose values have not kept up, or were set too high. The
    newest subdivision is one, so the newest homes run low.
  * Waterfront land in the larger file is priced low.
What is fine: ramblers, most neighborhoods, and the overall level.
The seeds were chosen so this story shows clearly at these sample sizes.

Run:  python generate_samples.py OUTPUT_FOLDER
"""
import sys
from pathlib import Path
import numpy as np
import pandas as pd

STYLES = ['Rambler', 'Two Story', 'Split Entry', 'Tri Level', '1.5 Story', 'Bungalow', 'Manufactured']
# Share of each style by decade built.
MIX = {
    1900: [0, .22, 0, 0, .40, .38, 0], 1910: [0, .20, 0, 0, .40, .40, 0], 1920: [.02, .13, 0, 0, .38, .47, 0],
    1930: [.10, .12, 0, 0, .43, .35, 0], 1940: [.42, .05, 0, 0, .38, .15, 0], 1950: [.80, .03, .01, .02, .12, .02, 0],
    1960: [.70, .04, .09, .16, .01, 0, 0], 1970: [.42, .07, .29, .15, 0, 0, .07], 1980: [.45, .20, .15, .07, .01, 0, .12],
    1990: [.40, .43, .02, .01, .01, 0, .13], 2000: [.31, .61, 0, 0, .01, 0, .07], 2010: [.29, .67, 0, 0, .01, 0, .03],
    2020: [.30, .67, 0, 0, 0, 0, .03]}
SIZE = {'Rambler': 1560, 'Two Story': 2320, 'Split Entry': 1880, 'Tri Level': 1790, '1.5 Story': 1610, 'Bungalow': 1080, 'Manufactured': 1400}
# What buyers pay for a style next to a rambler of the same size, age, and grade.
MARKET = {'Rambler': 1.04, 'Two Story': 1.00, 'Split Entry': .85, 'Tri Level': .87, '1.5 Story': 1.01, 'Bungalow': 1.05, 'Manufactured': .56}
# What the cost model thinks. Split entry and tri level are priced like any other house.
MODEL = {**MARKET, 'Split Entry': 1.02, 'Tri Level': 1.00}
QUAL = ['Low', 'Fair', 'Average', 'Average Plus', 'Good', 'Very Good', 'Excellent']
QF = dict(zip(QUAL, [.72, .85, 1.0, 1.11, 1.26, 1.50, 1.84]))
COND = ['Poor', 'Fair', 'Average', 'Good', 'Very Good']
CF = dict(zip(COND, [.72, .87, 1.0, 1.09, 1.17]))

# name, era center, era spread, price factor, size factor, lot acres, share of sales, level error, land table
LARGE = [
    ('Old Town', 1922, 12, 1.10, .95, .13, 74, 1, 'City'), ('Mill District', 1928, 16, .80, .86, .12, 61, 1.06, 'City'),
    ('College Hill', 1938, 15, 1.16, 1.02, .16, 52, 1, 'City'), ('North Hill', 1956, 9, 1.00, .95, .19, 83, 1, 'City'),
    ('Eastgate', 1964, 6, .95, .97, .21, 88, 1, 'City'), ('Westview', 1973, 6, 1.00, 1.02, .22, 104, 1, 'City'),
    ('Parkridge', 1976, 5, 1.03, 1.05, .23, 93, 1, 'City'), ('Cedar Grove', 1979, 7, .97, 1.00, .24, 77, 1, 'City'),
    ('Orchard Heights', 1986, 7, 1.02, 1.04, .22, 66, 1, 'City'), ('Stonebridge', 1996, 5, 1.08, 1.08, .19, 81, 1, 'Suburban'),
    ('Fox Hollow', 2003, 4, 1.09, 1.10, .16, 92, 1, 'Suburban'), ('Summit Ridge', 2007, 6, 1.24, 1.24, .21, 58, 1, 'Suburban'),
    ('Harvest Glen', 2016, 4, 1.10, 1.06, .12, 97, 1, 'Suburban'), ('Meadowlark', 2021, 2, 1.11, 1.05, .11, 63, .90, 'Suburban'),
    ('River Flats', 1969, 17, .82, .92, .45, 39, 1, 'Rural'), ('South Prairie', 1978, 19, .98, 1.02, 2.1, 47, 1, 'Rural'),
    ('Lower Valley', 1961, 25, .93, 1.0, 1.9, 34, 1, 'Rural'), ('Upper Valley', 1977, 18, .79, .95, 3.2, 31, 1.07, 'Rural'),
    ('Bay Shore', 1982, 21, 1.45, 1.12, .38, 27, 1, 'Waterfront'), ('Lake Ellen', 1984, 17, 1.23, 1.02, .36, 23, 1, 'Waterfront'),
    ('Hillcrest', 1967, 8, 1.02, 1.0, .23, 41, 1, 'City'), ('Quarry Road', 1982, 14, .92, .98, 1.4, 22, 1, 'Rural'),
    ('Depot', 1933, 17, .85, .87, .13, 18, 1, 'City'), ('Pine Terrace', 1999, 6, 1.0, 1.0, .18, 29, 1, 'Suburban'),
    ('Creekside', 1990, 8, 1.03, 1.03, .22, 26, 1, 'Suburban'), ('Alder Point', 1974, 15, 1.12, .93, .31, 13, .82, 'Waterfront'),
    ('Granite Pass', 1985, 14, .70, .82, 1.1, 9, 1, 'Rural'), ('Homestead', 1971, 21, .90, 1.0, 5.2, 14, 1, 'Rural'),
    ('Ferry Road', 1958, 21, .88, .93, .8, 7, 1.15, 'Rural'), ('Sawyer Creek', 1981, 15, .84, .94, 2.7, 8, 1, 'Rural'),
    ('Tamarack', 1993, 9, .96, 1.02, 2.4, 6, 1, 'Rural'), ('Island View', 1988, 16, 1.30, 1.05, .9, 5, .90, 'Waterfront'),
    ('Junction', 1949, 21, .74, .88, .3, 4, 1, 'Rural'), ('Skyline', 2009, 8, 1.36, 1.38, 1.2, 11, 1, 'Suburban'),
    ('Old Mill Road', 1946, 24, .83, .93, 1.0, 3, 1, 'Rural'), ('Bluff', 1979, 18, 1.22, 1.08, .8, 3, 1, 'Suburban'),
    ('Landing', 1964, 23, .92, .9, .4, 2, 1, 'Rural')]
SMALL = [
    ('Town Center', 1926, 17, .92, .92, .16, 34, 1, 'Town'), ('Schoolhouse', 1957, 11, 1.00, .96, .20, 27, 1, 'Town'),
    ('Fairground', 1972, 7, 1.02, 1.0, .23, 31, 1, 'Town'), ('Butte View', 1979, 7, 1.05, 1.04, .26, 23, 1, 'Town'),
    ('Wheatland', 1996, 9, 1.15, 1.08, .22, 17, 1, 'Town'), ('Coulee Ridge', 2013, 7, 1.27, 1.14, .24, 14, .89, 'Town'),
    ('Riverbend', 1968, 19, .97, .96, .7, 13, 1, 'Rural'), ('Grange', 1959, 25, .88, .96, 3.1, 9, 1, 'Rural'),
    ('North Bench', 1981, 17, 1.00, 1.03, 4.6, 11, 1, 'Rural'), ('South Bench', 1977, 18, .96, 1.0, 5.3, 8, 1, 'Rural'),
    ('Rail Yard', 1931, 17, .70, .84, .15, 9, 1.08, 'Town'), ('Lakeside', 1983, 17, 1.52, .96, .3, 7, 1, 'Lake'),
    ('Dry Creek', 1974, 21, .80, .95, 9.0, 5, 1, 'Rural'), ('Orchard Loop', 1970, 16, .98, 1.0, 1.6, 6, 1, 'Rural'),
    ('Hilltop', 2001, 11, 1.32, 1.22, 1.9, 4, 1, 'Rural'), ('Pioneer', 1951, 23, .76, .9, .3, 5, 1, 'Town'),
    ('Canyon', 1986, 15, .85, .92, 11.0, 4, 1, 'Rural'), ('Crossroads', 1961, 22, .82, .92, .9, 3, 1, 'Rural'),
    ('Timber Flat', 1978, 17, .74, .84, 3.8, 3, 1.1, 'Rural'), ('Mesa', 1990, 15, .99, 1.02, 6.4, 4, 1, 'Rural'),
    ('Granary', 1944, 21, .73, .9, .4, 2, 1, 'Town'), ('Ditch Road', 1966, 20, .82, .93, 2.2, 2, 1, 'Rural'),
    ('Saddle Rock', 1994, 14, 1.12, 1.05, 14.0, 2, 1, 'Rural'), ('Stage Stop', 1953, 23, .71, .86, 1.0, 2, 1, 'Rural'),
    ('Vista', 2005, 9, 1.22, 1.13, .8, 1, 1, 'Town'), ('Spring Hollow', 1972, 19, .84, .92, 7.7, 1, 1, 'Rural')]


def build(hoods, seed, base, level, noise, trend, start_parcel, waterfront, bend):
    r = np.random.default_rng(seed)
    rows = []
    for name, era, spread, price, size, lot, n, err, table in hoods:
        for _ in range(n):
            yr = int(np.clip(round(r.normal(era, spread)), 1901, 2024))
            style = r.choice(STYLES, p=MIX[yr // 10 * 10])
            sf = SIZE[style] * size * (1 + .12 * (yr >= 1995)) * np.exp(r.normal(0, .21))
            sf = int(np.clip(sf, 560, 5600))
            # Better grades go with newer, bigger, and better located houses.
            z = .9 * np.log(price) / .2 + .7 * np.log(sf / 1700) / .3 + .55 * (yr - 1975) / 30 + r.normal(0, .75)
            if style == 'Manufactured': z -= 1.2
            q = QUAL[int(np.searchsorted([-2.6, -1.25, .75, 1.55, 2.6, 3.8], z))]
            age = 2025 - yr
            c = COND[int(np.searchsorted([-2.25, -1.25, .75, 1.75], r.normal(0, 1) - .10 * max(0, age - 45) / 20 + .4 * (age < 12)))]
            eff = int(np.clip(round(age * r.uniform(.45, .80) * {'Poor': 1.35, 'Fair': 1.15, 'Average': 1, 'Good': .75, 'Very Good': .55}[c]), 0, 75))
            ac = float(np.clip(lot * np.exp(r.normal(0, .42 if lot < 1 else .75)), .05, 40))
            view = r.random() < {'Waterfront': .75, 'Lake': .7}.get(table, .10 if price < 1.2 else .38)
            wf = table in ('Waterfront', 'Lake') and r.random() < .55
            plat = f'{name.upper()} DIV {r.integers(1, 5)}' if lot < .4 and r.random() < .8 else ''
            land = base * .37 * price * (ac / .2) ** (.16 if ac < 1 else .22) * (1.9 if wf else 1) * (1.22 if view else 1)
            unit = base * .63 / 1700
            house = lambda style_f, dep: unit * price ** .6 * sf * (1700 / sf) ** .26 * QF[q] * CF[c] * style_f[style] * dep
            true = land + house(MARKET, 1 - min(.0058 * eff, .42))
            # The model: style priced off cost, depreciation that stops early, view and waterfront short.
            m_land = land * (waterfront if wf else 1) * (.97 if view else 1)
            model = m_land + house(MODEL, 1 - min(.0058 * eff, .40)) * (1.03 if c in ('Poor', 'Fair') else 1)
            rows.append(dict(name=name, yr=yr, style=style, sf=sf, q=q, c=c, eff=eff, ac=round(ac, 2), plat=plat, table=('Waterfront' if table == 'Waterfront' else 'Lakefront') if wf else table if table not in ('Waterfront', 'Lake') else 'View',
                             true=true, model=model, land_share=m_land / model, err=err))
    d = pd.DataFrame(rows)
    # Bend the ends: high at the bottom fifth, low in the top quarter, flat between.
    p = d.true.rank(pct=True)
    ends = 1 + bend[0] * np.clip((.22 - p) / .22, 0, 1) - bend[1] * np.clip((p - .72) / .28, 0, 1) ** 1.3
    days = r.integers(0, 365, len(d))
    # Deeds record on weekdays, May 1, 2025 through April 30, 2026.
    when = pd.Series(pd.Timestamp('2025-05-01') + pd.to_timedelta(days, unit='D'))
    wd = when.dt.dayofweek
    when = when - pd.to_timedelta(np.where((wd > 4) & (days > 2), wd - 4, 0), unit='D') + pd.to_timedelta(np.where((wd > 4) & (days <= 2), 7 - wd, 0), unit='D')
    years = (when - pd.Timestamp('2026-01-01')).dt.days / 365.25
    price = d.true * np.exp(trend * years) * np.exp(noise * r.standard_t(7, len(d)) * .85)
    # People list and settle on familiar numbers.
    step = r.choice([5000, 1000, 500], len(d), p=[.52, .33, .15])
    sp = np.round(price / step) * step
    sp = np.where((sp % 5000 == 0) & (r.random(len(d)) < .22), sp - 50, sp)
    av = d.model * d.err * ends * level * np.exp(r.normal(0, noise * .42, len(d)))
    land = np.round(av * d.land_share, -2)
    out = pd.DataFrame({
        'Parcel': [f'P{x}' for x in start_parcel + np.cumsum(r.integers(3, 61, len(d)))],
        'Sale Date': when.dt.strftime('%Y-%m-%d'), 'Sale Price': sp.astype(int), 'Total AV': 0, 'Land AV': land.astype(int),
        'Improvement AV': np.round(av - land, -2).astype(int), 'Neighborhood': d['name'], 'Use Code': np.where(r.random(len(d)) < .03, 12, 11),
        'Land Table': d.table, 'Plat': d.plat, 'Style': d['style'], 'Year Built': d.yr, 'Effective Age': d.eff, 'Living Area': d.sf,
        'Acres': d.ac, 'Quality': d.q, 'Condition': d.c})
    out['Total AV'] = out['Land AV'] + out['Improvement AV']
    # Ordinary file problems: a sale between relatives, a partial interest, a
    # missing neighborhood, a sale of several parcels, and a row exported twice.
    k = r.choice(len(out), 6 if len(out) > 500 else 3, replace=False)
    out.loc[k[0], 'Sale Price'] = int(round(out.loc[k[0], 'Sale Price'] * .46, -3))
    out.loc[k[1], 'Neighborhood'] = ''
    out.loc[k[2], 'Parcel'] += '/P' + str(int(out.loc[k[2], 'Parcel'][1:]) + 1)
    if len(out) > 500:
        out.loc[k[3], 'Sale Price'] = int(round(out.loc[k[3], 'Sale Price'] * .52, -3))
        out.loc[k[4], 'Neighborhood'] = ''
        out = pd.concat([out, out.iloc[[k[5]]]])
    return out.sort_values(['Sale Date', 'Parcel']).reset_index(drop=True)


def samples():
    return {
        'sample-county-medium.csv': build(LARGE, 58, 545000, .925, .098, .034, 20431, .92, (.055, .055)),
        'sample-county-small.csv': build(SMALL, 574, 352000, .915, .118, .026, 10277, .90, (.09, .08)),
    }


if __name__ == '__main__':
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
    for name, df in samples().items():
        df.to_csv(folder / name, index=False, lineterminator='\n')
        print(name, len(df))
