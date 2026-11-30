# Same points, different seasons: the 2025/26 Premier League

Tang Chi In (MC660146)  
CISC7204 Data Science and Data Visualization, University of Macau, Class G Team 02

**Status:** completed

## Problem

A league table ranks clubs by points. This project asks what that ranking leaves out when two clubs finish on the same total. In the 2025/26 men's Premier League, three pairs do: Brentford and Brighton on 53, Chelsea and Fulham on 52, and Everton and Newcastle on 49.

## Data

| File | What one row is | Source |
| --- | --- | --- |
| `Datasets/season-2526.csv` | One fixture. 380 matches, 15 August 2025 to 24 May 2026. | [DataHub English Premier League](https://datahub.io/football/english-premier-league), originally [Football-Data](https://www.football-data.co.uk/) |
| `Datasets/players_data-2025_2026.csv` | One player-club record in the source file. The notebook keeps 551 Premier League rows. | [Football Players Stats 2025–2026, Hubert Sidorowicz](https://www.kaggle.com/datasets/hubertsidorowicz/football-players-stats-2025-2026) |
| `Datasets/team_analysis.csv` | One club. The earlier 20-club summary, used only as a check. | Team 02 |

The fixture file is a public football results file and is cited above. The player file is a public Kaggle dataset; this copy is the one used for the course project. No passwords, keys, or private personal records are included.

## Methods and tools

The notebook reads the three CSV files, checks the fixtures, and builds one row per club per match (760 team-match rows). Points are 3 for a win and 1 for a draw. It then compares home and away points, goal difference, shots, and player-attributed goals. Tools are pandas, NumPy, matplotlib, seaborn, empiricaldist, SciPy, scikit-learn, and Cartopy. `make_figures.py` redraws the two summary charts in `figures/` from the same files.

My part of the team notebook was the player file: keep the Premier League rows, map club names onto the fixture names, and calculate scorer shares with player-attributed goals as the denominator.

## Findings

Chelsea and Fulham both finish on 52 points. Chelsea's goal difference is +6 and Fulham's is −4. Fulham took 35 points at home and 17 away. Chelsea took 26 at each venue. Brentford and Brighton have the same record, 14 wins, 11 draws and 13 losses, but Brentford scored 0.136 goals per shot and Brighton 0.105.

The notebook checks the rebuilt club totals against `team_analysis.csv`: 12 fields for 20 clubs, 240 comparisons, 0 mismatches. Fixture goals are 1,045 and player-attributed goals are 1,005. The gap of 40 equals the own-goal count on the retained player rows.

## One limitation

These comparisons describe this season. They do not show why a club finished where it did, and they do not say what the next season would do. A shared points total is not a shared way of playing.

## Run the analysis

Use the project folder as the working directory. The notebook finds the CSV files in `Datasets/`.

```sh
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python make_figures.py
python -m notebook cisc7204-Class_G-Team_02-SemesterProject_analyse.ipynb
```

On macOS or Linux, activate with `source .venv/bin/activate`. Restart the notebook kernel and run all cells from the top. The map cell needs an internet connection the first time, so Cartopy can download the Natural Earth coastline.

`python make_figures.py` writes:

- `figures/points_goal_difference.png`
- `figures/home_away_points.png`
