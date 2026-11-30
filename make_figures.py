"""Draw the two summary figures used in the portfolio.

The notebook remains the full analysis. This script only redraws two
checks from the same CSV files: season points against goal difference,
and home versus away points for the three level pairs.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "Datasets"
OUT = ROOT / "figures"
OUT.mkdir(exist_ok=True)

PAIRS = ["Brentford", "Brighton", "Chelsea", "Fulham", "Everton", "Newcastle"]


def venue_points(fixtures: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for match in fixtures.itertuples(index=False):
        home_goals, away_goals = int(match.FTHG), int(match.FTAG)
        if home_goals > away_goals:
            home_pts, away_pts = 3, 0
        elif home_goals == away_goals:
            home_pts, away_pts = 1, 1
        else:
            home_pts, away_pts = 0, 3
        rows.append((match.HomeTeam, home_pts, match.AwayTeam, away_pts))
    home = pd.DataFrame([(a, b) for a, b, _, _ in rows], columns=["Team", "Home"])
    away = pd.DataFrame([(c, d) for _, _, c, d in rows], columns=["Team", "Away"])
    return home.groupby("Team").sum().join(away.groupby("Team").sum())


def main() -> None:
    teams = pd.read_csv(DATA / "team_analysis.csv")
    fixtures = pd.read_csv(DATA / "season-2526.csv")
    teams["GD"] = teams["GF"] - teams["GA"]
    venues = venue_points(fixtures)
    teams = teams.merge(venues, on="Team")
    if not (teams["Home"] + teams["Away"] == teams["Points"]).all():
        raise SystemExit("Home points plus away points do not match the season total.")

    plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

    fig, ax = plt.subplots(figsize=(8.2, 5.4))
    other = teams[~teams["Team"].isin(PAIRS)]
    tied = teams[teams["Team"].isin(PAIRS)]
    ax.axhline(0, color="#9aa39a", linewidth=0.8)
    ax.scatter(other["Points"], other["GD"], s=36, color="#006b63", label="Other clubs", zorder=2)
    ax.scatter(
        tied["Points"],
        tied["GD"],
        s=70,
        facecolors="white",
        edgecolors="#b86718",
        linewidths=1.8,
        label="Level on points",
        zorder=3,
    )
    label_offset = {
        "Brentford": (34, -4),
        "Brighton": (10, 8),
        "Chelsea": (-64, 10),
        "Fulham": (16, -14),
        "Everton": (-58, -14),
        "Newcastle": (-74, 8),
    }
    for row in tied.itertuples(index=False):
        ax.annotate(
            row.Team,
            (row.Points, row.GD),
            textcoords="offset points",
            xytext=label_offset[row.Team],
            fontsize=8,
        )
    ax.set_xlabel("Season points")
    ax.set_ylabel("Goal difference")
    ax.set_title("2025/26 Premier League: same points, different goal difference")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "points_goal_difference.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    order = teams[teams["Team"].isin(PAIRS)].sort_values(["Points", "Team"], ascending=[False, True])
    fig, ax = plt.subplots(figsize=(8.2, 5.2))
    y = range(len(order))
    ax.barh(list(y), order["Home"], height=0.36, color="#006b63", label="Home points")
    ax.barh([i + 0.38 for i in y], order["Away"], height=0.36, color="#b86718", label="Away points")
    ax.set_yticks([i + 0.19 for i in y])
    ax.set_yticklabels(order["Team"])
    ax.invert_yaxis()
    ax.set_xlabel("Points from 19 matches")
    ax.set_title("How the three level pairs split home and away points")
    ax.legend(frameon=False, loc="center left", bbox_to_anchor=(1.02, 0.5))
    fig.tight_layout()
    fig.savefig(OUT / "home_away_points.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
