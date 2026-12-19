# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/global-power-plants.csv')))
cap=collections.defaultdict(float); n=collections.Counter(); cc=collections.defaultdict(float)
for x in r: cap[x['primary_fuel']]+=float(x['capacity_mw']); n[x['primary_fuel']]+=1; cc[x['country_long']]+=float(x['capacity_mw'])
T=sum(cap.values()); N=len(r)
print(N, len({x['country'] for x in r}), T/1000)
for f in ('Coal','Solar','Gas','Oil','Hydro','Nuclear','Wind'): print(f, n[f], n[f]/N, cap[f]/1000, cap[f]/T)
print(sorted(((v/1000, k) for k, v in cc.items()), reverse=True)[:3], (cc['China']+cc['United States of America'])/T)
PY
```

Expected: 34,936 plants, 167 countries, 5,707 GW. Coal 2,330 plants (6.7%), 1,966 GW (34.4%); Solar 10,665 (30.5%), 188 GW (3.3%); coal+gas+oil 65.2% (Petcoke negligible); hydro 18.5%, nuclear 7.1%, wind 4.6%. China 1,415 GW, US 1,205 GW (45.9% together), India 316 GW.
