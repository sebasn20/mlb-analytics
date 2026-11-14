from pathlib import Path
import pandas as pd

# finds project folder from script location
ROOT = Path(__file__).resolve().parent.parent

# both used later for simplicity when reading csv files
RAW = ROOT / "data" / "raw"
CLEAN = ROOT / "data" / "clean"

# encoding="utf-8-sig" handles hidden marker that excel adds to start of file
bat = pd.read_csv(RAW/"fg_team_batting_2015_2025.csv", encoding="utf-8-sig")
pit = pd.read_csv(RAW/"fg_team_pitching_2015_2025.csv", encoding="utf-8-sig")
hist_2015_2025 = pd.read_csv(RAW/"team_results_2015_2025.csv", encoding="utf-8-sig")
hist_2026 = pd.read_csv(RAW/"team_results_2026.csv", encoding="utf-8-sig")

# dictionary of {oldName: newName}
rename_map = {
    "Barrel%": "Barrel_pct",
    "HardHit%": "HardHit_pct",
    "wRC+": "wRC_plus",
    "GB%": "GB_pct",
    "FB%": "FB_pct",
    "HR/9": "HR_per_9",
    "Stuff+": "Stuff_plus",
    "Location+": "Location_plus",
}

bat = bat.rename(columns=rename_map)
pit = pit.rename(columns=rename_map)

print(bat.columns.tolist())
print(pit.columns.tolist())

bat_pct_columns = ["BB_pct_bat", "K_pct_bat", "Barrel_pct", "HardHit_pct"]
pit_pct_columns = ["GB_pct", "FB_pct", "BB_pct_pit", "K_pct_pit"]

for col in bat_pct_columns:
    bat[col] = bat[col].str.replace("%", "", regex=False).astype(float)

for col in pit_pct_columns:
    pit[col] = pit[col].str.replace("%", "", regex=False).astype(float)

print(bat[bat_pct_columns].head())
print(bat.dtypes)

print("Before merge:", len(bat), len(pit), len(hist_2015_2025))

team = bat.merge(pit, on=["Season", "Team"], how="inner")
print("After batting + pitching:", len(team))

team = team.merge(hist_2015_2025, on=["Season", "Team"], how="inner")
print("after adding results:", len(team))


team["G"] = team["W"]+team["L"]
team["win_pct"] = team["W"]/team["G"]
team["run_diff"] = team["R"] - team["RA"]
team["pythag_win_pct"] = team["R"] ** 2 / (team["R"] ** 2 + team["RA"] ** 2)
team["is_2020"] = team["Season"] == 2020
team["post_2023"] = team["Season"] >= 2023

print(team[["Season", "Team", "W", "L", "G", "win_pct", "run_diff", "pythag_win_pct"]].head())

team["franchise"] = team["Team"].replace({"ATH": "OAK"})

hist_2026["G"] = hist_2026["W"]+hist_2026["L"]
hist_2026["win_pct"] = hist_2026["W"]/hist_2026["G"]
hist_2026["run_diff"] = hist_2026["R"] - hist_2026["RA"]
hist_2026["franchise"] = hist_2026["Team"].replace({"ATH": "OAK"})

team.to_csv(CLEAN / "team_seasons.csv", index=False)
hist_2026.to_csv(CLEAN / "team_results_2026.csv", index=False)

print("Saved:", team.shape, hist_2026.shape)