# Fact sheet (excluded from DataHub sync)
Print everything below with one paste, from the dataset folder:

```
python3 - <<'EOF'
import csv
L=list(csv.DictReader(open("data/countries.csv"))); R={(r["country"],int(r["year"])):r for r in L}
g=lambda c,y,f="immigration":float(R[c,y][f])
print("countries",len({c for c,_ in R}),"years",min(y for _,y in R),max(y for _,y in R))
N=[r for r in L if r["year"]=="2024" and r["eu_member"]=="true"]; print("EU countries with 2024 figures",len(N))
for f in ("immigration","net_migration","immigration_per_1000","emigration_per_1000"):
    t=sorted(((float(r[f]),r["country"]) for r in N),reverse=True); print(f,"2024 top",t[:5],"bottom",t[-2:])
print("Spain minus Germany",g("Spain",2024)-g("Germany",2024),"net Spain 2013",g("Spain",2013,"net_migration"),"flag 2021:",R["Spain",2021]["immigration_status"])
print("per 1,000",{c:g(c,2024,"immigration_per_1000") for c in ("Spain","Germany","Italy","France")})
print("Germany",{y:g("Germany",y) for y in (2008,2009,2015,2022,2024)})
print("EU, more left than arrived in 2024",[r["country"] for r in N if int(r["net_migration"])<0],"Croatia net",g("Croatia",2017,"net_migration"),g("Croatia",2024,"net_migration"))
E=[(r["year"],int(r["immigration"]),int(r["emigration"])) for r in csv.DictReader(open("data/european-union.csv"))]
print("EU total",E[0][0],"on; immigration peak",max((i,y) for y,i,_ in E),"latest",E[-1],"emigration max",max((o,y) for y,_,o in E))
print("UK last year",max(y for c,y in R if c=="United Kingdom"))
print("Spain",{y:(R["Spain",y]["immigration"],R["Spain",y]["emigration"],R["Spain",y]["net_migration"]) for y in (2013,2015,2019,2020,2021,2024)})
e={int(y):o for y,_,o in E}; print("EU departures 2019 to 2024",e[2024]-e[2019],"of which Spain",g("Spain",2024,"emigration")-g("Spain",2019,"emigration"))
print("Portugal",{y:(R["Portugal",y]["immigration"],R["Portugal",y]["immigration_status"]) for y in (2020,2021)})
first={}
for r in L:
    if r["immigration"]: first[r["country"]]=min(first.get(r["country"],9999),int(r["year"]))
print("countries with 1990",sum(v==1990 for v in first.values()),"first year France, Romania",first["France"],first["Romania"])
print("highest rates in 2024, all countries",sorted(((float(r["immigration_per_1000"]),r["country"]) for r in L if r["year"]=="2024" and r["immigration_per_1000"]),reverse=True)[:3])
EOF
```

Printed on 23 December 2026:

```
countries 35 years 1990 2024
EU countries with 2024 figures 27
immigration 2024 top [(1288562.0, 'Spain'), (1078504.0, 'Germany'), (451583.0, 'Italy'), (438626.0, 'France'), (394904.0, 'Portugal')] bottom [(14701.0, 'Latvia'), (6824.0, 'Slovakia')]
net_migration 2024 top [(626268.0, 'Spain'), (494274.0, 'Germany'), (262680.0, 'Italy'), (206033.0, 'Portugal'), (175393.0, 'France')] bottom [(1374.0, 'Estonia'), (-4236.0, 'Latvia')]
immigration_per_1000 2024 top [(59.8, 'Malta'), (41.5, 'Cyprus'), (38.0, 'Luxembourg'), (35.0, 'Portugal'), (26.4, 'Spain')] bottom [(6.4, 'France'), (1.3, 'Slovakia')]
emigration_per_1000 2024 top [(41.2, 'Malta'), (27.6, 'Cyprus'), (24.3, 'Luxembourg'), (16.7, 'Portugal'), (13.6, 'Spain')] bottom [(2.0, 'Bulgaria'), (0.8, 'Slovakia')]
Spain minus Germany 210058.0 net Spain 2013 -251531.0 flag 2021: break in series
per 1,000 {'Spain': 26.4, 'Germany': 12.9, 'Italy': 7.7, 'France': 6.4}
Germany {2008: 682146.0, 2009: 346216.0, 2015: 1595865.0, 2022: 1977121.0, 2024: 1078504.0}
EU, more left than arrived in 2024 ['Latvia'] Croatia net -31799.0 31394.0
EU total 2013 on; immigration peak (7326165, '2022') latest ('2024', 5890521, 3321404) emigration max (3321404, '2024')
UK last year 2019
Spain {2013: ('280772', '532303', '-251531'), 2015: ('342114', '343875', '-1761'), 2019: ('750480', '296248', '454232'), 2020: ('467918', '248561', '219357'), 2021: ('887960', '696866', '191094'), 2024: ('1288562', '662294', '626268')}
EU departures 2019 to 2024 759026 of which Spain 366046.0
Portugal {2020: ('83654', ''), 2021: ('222775', '')}
countries with 1990 17 first year France, Romania 2006 2008
highest rates in 2024, all countries [(59.8, 'Malta'), (44.0, 'Moldova'), (41.5, 'Cyprus')]
```

From Eurostat's article "Migration to and from the EU" (read 23 December 2026), not from the CSVs: 1.5 million of the 2024 moves were between EU countries; which countries leave out Ukrainians under temporary protection in 2022, 2023 and 2024. The same article gives Spain 1,288,600, Germany 1,078,500, Italy 451,600 and France 438,600 for 2024, and rates of 60, 42 and 38 per 1,000 for Malta, Cyprus and Luxembourg, matching ours. From Destatis, WISTA 4/2025: Germany's 12-month figures are estimates and the method has been revised. Destatis's table [Migration between Germany and foreign countries](https://www.destatis.de/EN/Themes/Society-Environment/Population/Migration/Tables/migration-year-01.html) (as at 1 June 2026) gives 1,694,192 arrivals in 2024. INE's [release on 2024](https://www.ine.es/dyngs/Prensa/EMCR2024.htm), methodological note: net balances "se pueden considerar comparables con la serie anterior", while external migration flows are higher in the new series.
