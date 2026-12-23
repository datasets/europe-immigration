In 2013, 250,000 more people left Spain than arrived. In 2024, 630,000 more arrived than left, the biggest gain of any EU country. This dataset gives the number of people moving to and leaving 35 European countries, going back as far as 1990, the difference between the two, and rates per 1,000 residents.

Updated annually. The newest year is 2024.

## What stands out

- **Spain also has the most arrivals.** About 1.3 million people moved there in 2024, against 1.1 million in Germany and about 450,000 in Italy and 440,000 in France.
- **In the EU, small countries have the highest rates.** Malta had 60 arrivals per 1,000 residents in 2024, Cyprus 42 and Luxembourg 38. Malta also had the EU's highest rate of departures, 41 per 1,000.
- **Moves to EU countries are down from their peak.** They reached 7.3 million in 2022, the year Russia invaded Ukraine, and fell to 5.9 million in 2024. About 1.5 million of those were from one EU country to another, [according to Eurostat](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Migration_to_and_from_the_EU).
- **More departures are recorded too, but half the rise is Spain.** About 3.3 million people left an EU country in 2024, 760,000 more than in 2019. Spain supplies 370,000 of that, and its departures jumped from 250,000 to 700,000 in 2021, the year it changed how it counts.
- **Latvia was the only EU country where more people left than arrived** in 2024. Croatia, which lost about 32,000 people this way in 2017, gained about 31,000.

## Data

- `data/countries.csv`: one row per country and year, with immigration, emigration, net migration, the same three per 1,000 residents, the population, and Eurostat's warnings about breaks and estimates in plain words.
- `data/european-union.csv`: the 27 EU countries added together since 2013.

A migrant here is anyone who moves to live in another country for at least 12 months. That includes people returning to their own country and EU citizens moving within the EU.

## Caveats

- **The EU total counts moves inside the EU.** Someone moving from France to Spain is in both the arrivals and the departures.
- **Ukrainians are not counted everywhere.** Most countries include people from Ukraine under temporary protection. Poland and Slovakia leave them out in every year. For 2022, so did Bulgaria, Finland, Sweden, Switzerland and Liechtenstein; Sweden and Liechtenstein still did for 2023.
- **Only 17 of the 35 countries go back to 1990.** France starts in 2006 and Romania in 2008.
- **Years before 2009 follow each country's own rules.** Germany's figure halved in 2009, when it moved to the common 12-month definition.
- **Spain changed how it counts in 2021.** Its statistics office [says](https://www.ine.es/dyngs/Prensa/EMCR2024.htm) net migration can be compared with the earlier figures, but arrivals and departures are both higher under the new method. So compare Spain's net figures across 2021, not its arrivals or departures.
- **Portugal's figures jump in 2021 as well**, from 84,000 arrivals to 223,000, and Eurostat gives no flag. We don't know how much of that is a change in counting.
- **Spain leads only on Eurostat's 12-month definition.** Germany's statistics office [counts 1.7 million arrivals](https://www.destatis.de/EN/Themes/Society-Environment/Population/Migration/Tables/migration-year-01.html) in 2024, because it includes shorter stays. The German figures here are its estimate of who stayed 12 months, and the [method has been revised](https://www.destatis.de/EN/Methods/WISTAScientificJournal/Downloads/further-development-method-estimating-long-term-migration-042025.pdf).
- **Some countries are missing.** The UK stops in 2019. Serbia, Albania, Bosnia and Herzegovina, Belarus, Türkiye, Russia and Ukraine are not included.
- **Net migration here is arrivals minus departures.** Eurostat's population tables carry another version with statistical corrections.

## Source and licence

Source: Eurostat, [Immigration by age and sex](https://ec.europa.eu/eurostat/databrowser/view/migr_imm8/default/table) (migr_imm8) and [Emigration by age and sex](https://ec.europa.eu/eurostat/databrowser/view/migr_emi2/default/table) (migr_emi2), last updated by Eurostat on 28 November 2026, and [population](https://ec.europa.eu/eurostat/databrowser/view/demo_gind/default/table) (demo_gind), 27 October 2026. Accessed on 23 December 2026. Eurostat's [notes on methods](https://ec.europa.eu/eurostat/cache/metadata/en/migr_immi_esms.htm) list each country's sources.

Licence: CC BY 4.0. Eurostat's [copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) says: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." It makes an exception for countries outside the EU, EFTA and the official candidates, whose data "may not be reused for commercial purposes"; here that could affect the UK. Net migration and rates worked out by DataHub. Eurostat is not responsible for this version.

## Upkeep

Living, updated annually: a [GitHub Actions workflow](https://github.com/datasets/europe-immigration/blob/main/.github/workflows/update.yml) checks Eurostat in January, March, April, June, September and December. A new year usually arrives in March. The build stops if the columns, flags or list of countries change, or if figures disappear. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
