# Air traffic during the COVID-19 crisis — April vs. May 2020

Final project of the **Programming for Data Science** course (Hugo Alatrista-Salas).

We follow the KDD process (Knowledge Discovery in Databases) to extract and visualize useful information from a real multidimensional dataset: the list of all the flights recorded by the **OpenSky Network** in **April 2020** (peak of the COVID-19 lockdowns) and **May 2020** (beginning of the reopening), i.e. 1,931,172 flights.

## Team

| Member | Role |
|---|---|
| **Edgar Merceron** (Team Leader) | GitHub repository & README, data loading, cleaning & exploration, main block assembly |
| Nils Demougeot | Query 1: Aggregation / Grouping & Query 2: Frequent Pattern Mining |
| Baptiste Wehry | Query 3: Temporal Analysis & Forecasting |
| Timothée Soulez Barselo | Query 4: Spatial Analysis & Clustering |
| Sacha Sommier | Python Dash Dashboard & HTML/PDF export |

## Dataset

*Crowdsourced air traffic data from The OpenSky Network 2020* — X. Olive, M. Strohmeier, J. Lübbe, Zenodo, DOI [10.5281/zenodo.7923702](https://doi.org/10.5281/zenodo.7923702) (non-commercial license).
Reference paper: M. Strohmeier et al., *Crowdsourced air traffic data from the OpenSky Network 2019–2020*, Earth System Science Data 13(2), 2021, [doi:10.5194/essd-13-357-2021](https://doi.org/10.5194/essd-13-357-2021).

Files used (stored in this repository):
- `flightlist_20200401_20200430.csv.gz` — April 2020 (842,905 flights)
- `flightlist_20200501_20200531.csv.gz` — May 2020 (1,088,267 flights)

The dataset is multidimensional:
- **temporal:** `firstseen`, `lastseen`, `day`;
- **spatial:** `origin`, `destination`, first and last positions (`latitude_1/2`, `longitude_1/2`, `altitude_1/2`);
- **analytical:** `callsign`, `number`, `icao24`, `registration`, `typecode`.

## What the notebook does

| Step | Content | Technique |
|---|---|---|
| Step 1 | Loading, exploration (data types, missing values, ranges, quality checks) and cleaning | pandas |
| Query 1 | Evolution of each type of flight (passenger airlines, cargo airlines, private & other) between April and May | Grouping / aggregation |
| Query 2 | Profile of each type of flight (distance, time of day, loop flights) | Frequent pattern mining (Apriori, association rules) |
| Query 3 | Daily traffic, weekly pattern, recovery per region and forecast of 1–14 June 2020 | Moving average, Prophet forecasting, backtesting (MAE / MAPE) |
| Query 4 | Air traffic hubs, top 50 routes and geographic rebound, World and per continent | Spatial clustering (DBSCAN with haversine distance) |
| Dashboard | All the results on 7 interactive 16:9 pages (overview, data quality, one page per query), with an HTML/PDF export | Python Dash, Plotly |

Every method is a Python function with a comment giving its name, input and output, and every function is called from the **main block** at the end of the notebook. Every indicator is explained in a markdown cell (how it is calculated, what it represents and how to read it).

## Repository content

| File | Description |
|---|---|
| `Merceron_notebook.ipynb` | **Final team notebook** (all steps and queries, main block, results) |
| `Merceron_slides.pdf` | Slides of the 5-minute presentation |
| `Merceron_slides.pptx` | Same slides in PowerPoint, with speaker notes |
| `flightlist_*.csv.gz` | The two monthly data files |
| `requirements.txt` | Python libraries needed to run the notebook |
| `exports/Merceron_dashboard.html` | Export of the dashboard: one 16:9 slide per page, interactive charts (open it in a browser) |
| `exports/Merceron_dashboard.pdf` | Same export as a PDF (one slide per page), proof of the dashboard |

## How to run

```bash
pip install -r requirements.txt
jupyter notebook Merceron_notebook.ipynb
```

Then run all the cells. The notebook reads the `.csv.gz` files directly (no need to decompress them). The full run takes a few minutes: it loads 1.9 million flights, trains several Prophet models and runs DBSCAN for 7 regions.

Tested with Python 3.11.

### Dashboard

The last step of the main block builds the dashboard and starts it:

- open the link printed under the main block, **http://127.0.0.1:8050/**, in a browser (F11 for full screen during a presentation);
- 7 pages, one per question: Overview, Data & quality, Flight types (Query 1), Flight profiles (Query 2), Recovery over time and Forecast (Query 3), Hubs & routes (Query 4, with a region selector);
- the app keeps running as long as the notebook kernel is running. If port 8050 is already used (for example after running the main block twice), restart the kernel or change the `port` value in the main block.

The same run also saves `exports/Merceron_dashboard.html`. To get the PDF version, open this file in a browser and use *Print → Save as PDF*.

## Limits

OpenSky only records the aircraft flying near one of its volunteer receivers: coverage is very good in North America and Europe and weaker elsewhere. All the results are therefore "flights recorded by OpenSky", not every flight in the world.
