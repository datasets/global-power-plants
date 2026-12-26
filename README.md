Coal plants are 7% of the world's power plants but 34% of their capacity; solar farms are 31% of the plants but 3% of the capacity. About 35,000 power plants in 167 countries and territories, with location, fuel, capacity and generation, as of around 2019. The World Resources Institute's Global Power Plant Database, version 1.3.0.

This is a frozen snapshot of the final release: WRI stopped updating the database in early 2022 (see Upkeep).

## What stands out

- **A few big plants hold most of the capacity.** The 2,330 coal plants hold 1,970 gigawatts, 34% of the 5,700 gigawatts in the database; the 10,665 solar farms hold 190 gigawatts, 3%.
- **Two countries dominate.** China (1,415 gigawatts) and the United States (1,205 gigawatts) hold 46% of all the capacity listed, ahead of India (316 gigawatts).
- **Fossil fuels lead**: coal, gas and oil plants hold 65% of the capacity; hydro 18%, nuclear 7%, wind 5%.

## Data

### data/global-power-plants.csv

The database as published by WRI (line endings, stray spaces and garbled accents in names tidied): one row per plant (34,936 rows), with country, name, identifier, capacity (MW), latitude and longitude, primary and other fuels, commissioning year, owner, data source and URL, reported annual generation (GWh) for 2013-2019 and WRI's estimates for 2013-2017.

### data/capacity-by-country-fuel.csv

Our summary: number of plants and total capacity by country and primary fuel (698 rows).

## Caveats

- **Out of date.** The database was last updated in 2021; where a plant's capacity year is given it is mostly 2017-2019, and most plants give none. The rapid growth of solar and wind since then, and plant closures, are not reflected.
- **Coverage is uneven.** Small plants, especially rooftop and small solar, are mostly missing, and coverage varies by country.
- **Some German names have a letter missing.** For 85 solar plants in Germany the source file has lost the ä, ö, ü or ß in the plant's or owner's name and shows "�" instead ("Altd�bern"). We left these as they are.
- **Estimated generation.** Many generation figures are WRI's model estimates (the estimated_ columns) rather than reported values.

## Source and licence

Source: World Resources Institute, Global Power Plant Database v1.3.0, https://github.com/wri/global-power-plant-database (output_database/global_power_plant_database.csv), retrieved 19 December 2026 (identical to the CSV in WRI's official v1.3.0 release zip); dataset page https://datasets.wri.org/dataset/globalpowerplantdatabase. `archive/` holds the CSV and the repository README as downloaded, and `SHA256SUMS`.

Licence: Creative Commons Attribution 4.0 (CC BY 4.0), as stated in the repository README ("available in CSV format ... under a Creative Commons-Attribution 4.0 (CC BY 4.0) license"). Please cite: Global Energy Observatory, Google, KTH Royal Institute of Technology in Stockholm, Enipedia, World Resources Institute. 2021. Global Power Plant Database version 1.3.0. Accessed through https://datasets.wri.org/datasets/global-power-plant-database on 19 December 2026.

## Upkeep

Frozen snapshot of the final release. WRI's repository says the project "is not currently maintained" and has "no planned updates"; this copy will not change unless a maintained successor appears.
