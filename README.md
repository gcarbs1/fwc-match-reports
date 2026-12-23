# How Much of It Was Walking

How much of the distance covered at the 2026 World Cup was walked? This project downloads the 104 post-match summary reports of the FIFA Training Centre, extracts the physical data of every player and shows the share of each outfield player's distance covered under 7 km/h.

**[Open the chart](https://gcarbs1.github.io/fwc-match-reports/)** and hover a dot to see the player.

[![Swarm chart of 728 outfield players of the 2026 World Cup by share of distance walked, with Lionel Messi alone at 64%](viz/walking_share.png)](https://gcarbs1.github.io/fwc-match-reports/)

## Summary

- **Players.** 728 outfield players with at least 9 km in the tournament, about one full match.
- **Share walked.** Distance under 7 km/h divided by total distance, over all matches, extra time included.
- **Result.** The median player walked 37% of their distance. Lionel Messi walked 64%, and the next player 55%.

## Structure

| path | content |
|---|---|
| [`notebooks/00-data_collection.ipynb`](notebooks/00-data_collection.ipynb) | reads the report hubs and downloads the PDFs |
| [`notebooks/01-physical_data_extraction.ipynb`](notebooks/01-physical_data_extraction.ipynb) | extracts the physical data tables and the position of each player |
| [`notebooks/02-walking_chart.ipynb`](notebooks/02-walking_chart.ipynb) | computes the share walked and draws the chart |
| `data/raw/` | report index, and the downloaded PDFs (not versioned) |
| `data/processed/` | player-match table, not versioned |
| `index.html` | the chart |
| `viz/` | image of the chart |

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Run the notebooks in order. The first run downloads about 600 MB of reports, and files already on disk are reused.
