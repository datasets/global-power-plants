"""Build data/*.csv from archive/global_power_plant_database.csv (WRI Global Power Plant Database v1.3.0).
    python3 scripts/build.py        (standard library only)

  data/global-power-plants.csv          the database as published: one row per plant (34,936)
  data/capacity-by-country-fuel.csv     our summary: plants and capacity by country and primary fuel
The plant table is copied unchanged apart from LF line endings and trimmed spaces, and names whose accents arrived garbled. The build stops if the header changes, a plant id repeats, or a
capacity does not parse.
"""
import collections, csv, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "archive" / "global_power_plant_database.csv"


TAIL = "".join(bytes([b]).decode("cp1252", "ignore") for b in range(0x80, 0xC0))
GARBLED = re.compile(f"[ÂÃÅâá][{re.escape(TAIL)}]+")


def ungarble(match):
    try:
        return match.group().encode("cp1252").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return match.group()


def repair(cell):
    """Undo accents read in the wrong encoding ("SociÃ©tÃ©") and stray escaping ("l\\'E") in the source file."""
    return GARBLED.sub(ungarble, cell.strip().replace("\\'", "'").replace(" Â ", " "))


def fail(msg):
    raise SystemExit(f"build: {msg}")


rows = list(csv.DictReader(open(SRC, encoding="utf-8")))
if list(rows[0])[:8] != ["country", "country_long", "name", "gppd_idnr", "capacity_mw", "latitude", "longitude", "primary_fuel"]:
    fail("header changed")
ids = [r["gppd_idnr"] for r in rows]
if len(set(ids)) != len(ids):
    fail("repeated plant id")
# LF line endings, spaces trimmed, garbled accents repaired; values otherwise unchanged.
with open(SRC, encoding="utf-8", newline="") as fin, open(ROOT / "data" / "global-power-plants.csv", "w", newline="") as fout:
    w = csv.writer(fout, lineterminator="\n")
    for row in csv.reader(fin):
        w.writerow([repair(c) for c in row])
agg = collections.defaultdict(lambda: {"plants": 0, "capacity_mw": 0.0})
for r in rows:
    a = agg[(r["country"], r["country_long"], r["primary_fuel"])]
    a["plants"] += 1
    a["capacity_mw"] += float(r["capacity_mw"])
out = [{"country_code": c, "country": cl, "primary_fuel": f, "plants": a["plants"], "capacity_mw": round(a["capacity_mw"], 3)}
       for (c, cl, f), a in sorted(agg.items())]
with open(ROOT / "data" / "capacity-by-country-fuel.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"{len(rows)} plants; data/capacity-by-country-fuel.csv: {len(out)} rows")
