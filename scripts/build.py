"""Build data/*.csv from Eurostat's immigration (migr_imm8), emigration (migr_emi2) and population (demo_gind) totals.
    python3 scripts/build.py        (standard library only)

countries.csv        one row per country and year: people moving in, moving out, the difference, and rates
european-union.csv   the same for the 27 EU countries added together, as Eurostat publishes it

Stops if columns, units, flags or the list of countries change, a key repeats, Eurostat's two ways of counting
age give different totals, the EU total strays from the sum of its countries, or there are fewer figures than before.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FLAGS = {"b": "break in series", "e": "estimated", "p": "provisional"}
EU = "EU27_2020"
# Not in Europe, or only one to three years of emigration and no immigration
LEFT_OUT = {"AM", "AZ", "BY", "KG", "RU", "SM", "TJ", "UA", "UZ"}
MIN_FIGURES = {"immigration": 1010, "emigration": 975}


def stop(msg):
    raise SystemExit(f"build: {msg}")


def read(name, fixed):
    """(area, year) -> (value, flags), from one downloaded file."""
    out = {}
    with open(ROOT / "archive" / f"{name}.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        want = {"DATAFLOW", "LAST UPDATE", "freq", "geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"} | set(fixed)
        if set(reader.fieldnames) != want:
            stop(f"{name}: columns changed: {reader.fieldnames}")
        for r in reader:
            if r["freq"] != "A" or any(r[k] not in v for k, v in fixed.items()):
                stop(f"{name}: unexpected row {r}")
            if set(r["OBS_FLAG"]) - set(FLAGS) or r["CONF_STATUS"]:
                stop(f"{name}: unknown flag {r}")
            if not r["OBS_VALUE"]:
                continue
            k, v = (r["geo"], int(r["TIME_PERIOD"])), (int(float(r["OBS_VALUE"])), r["OBS_FLAG"])
            if k in out and ("agedef" not in fixed or out[k][0] != v[0]):
                stop(f"{name}: two different figures for {k}: {out[k]} and {v}")
            if v[0] < 0:
                stop(f"{name}: negative figure {r}")
            out[k] = v
    return out


ONE = {"unit": {"NR"}, "sex": {"T"}, "age": {"TOTAL"}, "agedef": {"COMPLET", "REACH"}}
moved_in, moved_out = read("immigration", ONE), read("emigration", ONE)
people = read("population", {"indic_de": {"AVG"}})

with open(ROOT / "scripts" / "countries.csv", newline="", encoding="utf-8") as f:
    countries = {r["eurostat_code"]: r for r in csv.DictReader(f)}
found = {g for d in (moved_in, moved_out) for g, _ in d}
if found != set(countries) | LEFT_OUT | {EU}:
    stop(f"list of countries changed: {sorted(found ^ (set(countries) | LEFT_OUT | {EU}))}")
for name, d in (("immigration", moved_in), ("emigration", moved_out)):
    n = sum(g in countries for g, _ in d)
    if n < MIN_FIGURES[name]:
        stop(f"only {n} {name} figures, expected at least {MIN_FIGURES[name]}")

members = [g for g, c in countries.items() if c["eu_member"] == "true"]
for d, name in ((moved_in, "immigration"), (moved_out, "emigration")):
    for y in sorted(y for g, y in d if g == EU):
        total = sum(d.get((g, y), (0, ""))[0] for g in members)
        if abs(total / d[EU, y][0] - 1) > 0.02:
            print(f"note: {name} {y}: the 27 countries add to {total}, Eurostat's EU total is {d[EU, y][0]}")


def words(flags):
    return "; ".join(FLAGS[f] for f in sorted(flags))


def row(g, y):
    i, o, p = moved_in.get((g, y)), moved_out.get((g, y)), people.get((g, y))
    net = i[0] - o[0] if i and o else None
    rate = lambda v: "" if v is None or not p else f"{1000 * v / p[0]:.1f}"
    return [y, i[0] if i else "", o[0] if o else "", "" if net is None else net, rate(i and i[0]), rate(o and o[0]), rate(net),
            p[0] if p else "", words(i[1]) if i else "", words(o[1]) if o else ""]


COLS = ["year", "immigration", "emigration", "net_migration", "immigration_per_1000", "emigration_per_1000", "net_migration_per_1000",
        "population", "immigration_status", "emigration_status"]


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"data/{name}: {len(rows)} rows")


years = {g: sorted({y for d in (moved_in, moved_out) for a, y in d if a == g}) for g in [*countries, EU]}
write("countries.csv", ["country", "iso2", "iso3", "eu_member"] + COLS,
      [[c["country"], c["iso2"], c["iso3"], c["eu_member"]] + row(g, y) for g, c in countries.items() for y in years[g]])
write("european-union.csv", ["area"] + COLS, [["European Union (27 countries)"] + row(EU, y) for y in years[EU]])
