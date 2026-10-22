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