# Distance vs Top Speed at the 2026 World Cup

## Summary

Collects the FIFA Training Centre post-match summary reports of six FIFA tournaments, extracts the physical data tables from each PDF and shows the 2026 World Cup group stage in `index.html`:

- **Reports.** One PDF per match for the FIFA World Cup (2022, 2026), the FIFA U-20 World Cup (2023, 2025) and the FIFA U-17 World Cup (2023, 2025).
- **Physical data.** Distance covered by speed zone, high-speed runs, sprints and top speed, one row per player and match.
- **Visualization.** Each of the 48 teams of the 2026 group stage, placed by its per-match average distance and top speed.

## Structure

- `notebooks/00-data_collection.ipynb`: parses the report hubs, builds the match index and downloads the PDFs.
- `notebooks/01-physical_data_extraction.ipynb`: extracts the Physical Data pages, exports the tables and builds the visualization data.
- `data/raw/`: downloaded reports and their index (`match-reports/`).
- `data/processed/`: physical data tables ready for analysis.
- `index.html` and `html/`: static page; `app.js` (logic), `styles.css` (style) and `data/` (chart data).

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the notebooks in order, then serve the page locally:

```bash
python3 -m http.server 8000
```

## Outputs

| file | content |
| --- | --- |
| `data/raw/match-reports/match_reports_index.csv` | one report per row, with tournament, stage, group, teams, URL and local path |
| `data/raw/match-reports/download_failures.csv` | links that could not be downloaded |
| `data/processed/physical_data_full.csv` | one player per match and row, every tournament |
| `data/processed/physical_data_group_stage.csv` | the same table, group-stage matches only |
| `data/processed/physical_data_knockout_stage.csv` | the same table, knockout matches only |
| `html/data/teams.js` | per-team averages of the 2026 group stage, read by `index.html` |
