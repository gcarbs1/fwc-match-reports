# Distance vs Top Speed at the 2026 World Cup

How far did each team run, and how fast, in the group stage of the 2026 World Cup? This project collects the post-match summary reports of the FIFA Training Centre, extracts the physical data tables from each PDF and plots every team by its per-match average distance and top speed.

**[Open the chart](https://gcarbs1.github.io/fwc-match-reports/)**

[![Scatter plot of the 48 teams of the 2026 World Cup group stage, drawn as flags by average distance and top speed](viz/distance_vs_top_speed.png)](https://gcarbs1.github.io/fwc-match-reports/)

## Summary

- **Reports.** One PDF per match of the FIFA World Cup (2022, 2026), the U-20 World Cup (2023, 2025) and the U-17 World Cup (2023, 2025).
- **Physical data.** Distance by speed zone, high-speed runs, sprints and top speed, one row per player and match.
- **Chart.** The 48 teams of the 2026 group stage.

## Structure

| path | content |
|---|---|
| [`notebooks/00-data_collection.ipynb`](notebooks/00-data_collection.ipynb) | reads the report hubs, builds the match index and downloads the PDFs |
| [`notebooks/01-physical_data_extraction.ipynb`](notebooks/01-physical_data_extraction.ipynb) | extracts the physical data tables and builds the data of the chart |
| `data/raw/` | report index, and the downloaded PDFs (not versioned) |
| `data/processed/` | physical data tables, not versioned |
| `index.html`, `html/` | the chart |
| `viz/` | image of the chart |

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the notebooks in order. The first run downloads about 430 reports, more than 2 GB, and files already on disk are reused.
