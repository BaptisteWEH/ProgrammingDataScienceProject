# OpenSky Network Air Traffic Analysis (COVID-19: April–May 2020)

**Course:** Programming for Data Science — ESILV (Instructor: Hugo Alatrista-Salas)  
**Objective:** Apply the Knowledge Discovery in Databases (KDD) process to a real-world multidimensional dataset and build an interactive visualization dashboard (Plotly + Dash) summarizing key operational insights from European air traffic during the April–May 2020 COVID-19 lockdown and early recovery phase.

---

## 1. Team Organization & Responsibilities

| Member | Name | Role & Deliverables | Module | Git Branch |
| :--- | :--- | :--- | :--- | :--- |
| **Member 1** | **Timothée Soulez Barselo** *(Team Head)* | Data loading, cleaning, EDA, Query 1 (Grouping: Top 10 Airlines), repo coordination & final DVLC integration | `SoulezBarselo_notebook.ipynb` (`load_and_clean_data`, `explore_data`, `query_1_grouping`, `plot_query_1`) | `main` |
| **Member 2** | `[TODO] FirstName FamilyName` | Query 2 — Frequent Pattern Mining (`FP-Growth` / `Apriori` association rules) | `src/member2_fpm.py` (`query_2_fpm`, `plot_query_2`) | `feat/member2-fpm` |
| **Member 3** | `[TODO] FirstName FamilyName` | Query 3 — Spatial Clustering (`DBSCAN` / `K-Means` on departure coordinates or airport hubs) | `src/member3_spatial.py` (`query_3_spatial_clustering`, `plot_query_3`) | `feat/member3-spatial` |
| **Member 4** | `[TODO] FirstName FamilyName` | Query 4 — Temporal Forecasting (`Holt-Winters` / `SARIMA`) & External Dataset Enrichment | `src/member4_forecast.py` (`enrich_with_external_data`, `query_4_forecasting`, `plot_query_4`) | `feat/member4-forecast` |
| **Member 5** | `[TODO] FirstName FamilyName` | Interactive Dash Dashboard assembling all 4 Plotly figures + static HTML proof export | `src/member5_dashboard.py` (`launch_dashboard`) | `feat/member5-dashboard` |

---

## 2. Multidimensional Dataset Description

### Primary Dataset — The OpenSky Network (COVID-19 Air Traffic)
* **Source:** Crowdsourced Air Traffic Data from The OpenSky Network (Zenodo DOI: [`10.5281/zenodo.7923702`](https://zenodo.org/records/7923702))
* **Selected Window:** **April–May 2020** (`flightlist_20200401_20200430.csv.gz` and `flightlist_20200501_20200531.csv.gz`), capturing the deepest trough of European lockdowns in April 2020 followed by the initial recovery in May 2020 (`224,693` cleaned European departure flights across 61 days).
* **Multidimensional Structure:**
  1. **Temporal Dimension:** `firstseen` (UTC timestamp of first ADS-B signal), `lastseen` (UTC timestamp of last ADS-B signal), `day` (UTC flight date), and derived `duration_min`.
  2. **Spatial Dimension:** `latitude_1`, `longitude_1`, `altitude_1` (first detected position), `latitude_2`, `longitude_2`, `altitude_2` (last detected position), and four-letter ICAO airport codes `origin` and `destination`.
  3. **Analytical Dimension:** `callsign` (ATC flight identifier), derived 3-letter ICAO `airline` designator, `icao24` (unique transponder ID), and `typecode` (aircraft model, e.g., `A320`, `B738`, `B752`).

### External Dataset (+1 Bonus Point) — OurAirports
* **Source:** OurAirports Global Airport Database ([`airports.csv`](https://davidmegginson.github.io/ourairports-data/airports.csv))
* **Purpose:** Maps OpenSky 4-letter ICAO `origin` and `destination` codes (`ident`) to human-readable airport names, ISO country codes (`iso_country`), municipalities, and airport types (`large_airport`, `medium_airport`, etc.) to enrich spatial and temporal interpretations.

> **Note:** Raw `.csv` and `.csv.gz` files are excluded from Git via `.gitignore`. Use `scripts/download_data.py` to fetch them automatically into `data/`.

---

## 3. Repository Structure

```text
.
├── SoulezBarselo_notebook.ipynb   # Master notebook (final self-contained DVLC deliverable)
├── README.md                      # Project documentation, setup, and team workflow
├── requirements.txt               # Python dependencies for all 5 team members
├── .gitignore                     # Ignores heavy data files, venvs, and checkpoints
├── data/
│   └── .gitkeep                   # Local folder for downloaded OpenSky & OurAirports files
├── scripts/
│   └── download_data.py           # Automated downloader for Zenodo + OurAirports datasets
├── src/
│   ├── __init__.py                # Package initializer
│   ├── member2_fpm.py             # Member 2 skeleton: Query 2 (Frequent Pattern Mining)
│   ├── member3_spatial.py         # Member 3 skeleton: Query 3 (Spatial Clustering)
│   ├── member4_forecast.py        # Member 4 skeleton: External enrichment & Query 4 (Forecasting)
│   └── member5_dashboard.py       # Member 5 skeleton: Interactive Dash dashboard + HTML proof
└── deliverables/
    └── .gitkeep                   # Final slides (SoulezBarselo_slides.pdf) & dashboard proof (.html)
```

---

## 4. Quickstart & Setup Guide

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/<your-repo-name>.git
cd <your-repo-name>
```

### 2. Create and activate a virtual environment
```bash
python3 -m venv .venv
source .venv/bin/activate        # On Windows (PowerShell): .venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Download the datasets into `data/`
```bash
python scripts/download_data.py
```
This downloads `flightlist_20200401_20200430.csv.gz`, `flightlist_20200501_20200531.csv.gz`, and `airports.csv` into `data/` without overwriting existing files.

### 5. Launch the master notebook
```bash
jupyter notebook SoulezBarselo_notebook.ipynb
```

---

## 5. Team Git Workflow & Anti-Penalty Checklist

### Git Workflow (Avoid `.ipynb` Merge Conflicts!)
1. **Work on your dedicated branch and module:**
   ```bash
   git checkout -b feat/member2-fpm   # Replace with your assigned branch name
   ```
2. **Implement your functions inside your assigned file in `src/memberX_*.py`** while strictly preserving the function signatures, input/output contracts, and Plotly `go.Figure` return types defined in `SoulezBarselo_notebook.ipynb`.
3. **Never commit raw data files** (`.csv`, `.csv.gz`, `.parquet`) or `.ipynb_checkpoints/`.
4. **Open a Pull Request into `main`** once your module runs cleanly on `df_flights` from `load_and_clean_data()`.
5. **Final Integration:** Once all 4 feature branches are merged into `main`, the Team Head integrates all finalized functions and Markdown explanations directly into `SoulezBarselo_notebook.ipynb` so the DVLC deliverable is **100% self-contained** with every function defined and called inside `if __name__ == "__main__":`.

### Grading Rubric & Anti-Penalty Checklist
- [ ] **Function header comments (-2 pts penalty if missing):** Every function MUST be preceded by `# Function ...`, `# Input: ...`, and `# Output: ...` comments, plus inline comments explaining key lines.
- [ ] **Human-readable Markdown explanations (-2 pts penalty if missing):** Every indicator (EDA + Queries 1–4) MUST have a Markdown cell explaining how it is calculated, what it represents, and how to interpret the results.
- [ ] **Working Dashboard + Evidence (-2 pts penalty if missing/broken):** The Dash app must display all 4 query figures, clearly show all **5 team member names** and the **dataset name**, and export a static HTML proof (`deliverables/SoulezBarselo_dashboard.html`).
- [ ] **Informative GitHub README (-2 pts penalty if missing):** Keep this `README.md` up to date with real member names and the final repository link.
- [ ] **Full Team Readiness for Demo Day (-8 pts penalty if any member is absent or unable to present):** The instructor randomly picks **one** team member right before the demo to run and explain the entire `SoulezBarselo_notebook.ipynb` uploaded on DVLC. **Every member must be able to run and explain all 4 queries and the dashboard.**
