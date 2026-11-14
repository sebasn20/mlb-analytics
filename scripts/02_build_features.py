import pandas as pd

team = pd.read_csv("../data/clean/team_seasons.csv")
team = team.sort_values(["franchise", "Season"]).reset_index(drop=True)

print(team.shape)
team["win_pct"] = team["win_pct"].round(2)
print(team[["franchise", "Season", "Team", "win_pct"]].head(12))

lag_columns = ["wOBA", "wRC_plus", "ISO", "BABIP", "K_pct_bat", "BB_pct_bat",
            "Barrel_pct", "HardHit_pct", "BsR", "Def",
            "FIP", "xFIP", "SIERA", "K_pct_pit", "BB_pct_pit", "HR_per_9",
            "GB_pct", "win_pct", "run_diff"]

for col in lag_columns:
    team[col + "_prev"] = team.groupby("franchise")[col].shift(1)

team["prev_season"] = team.groupby("franchise")["Season"].shift(1)

team["prev_is_2020"] = team["prev_season"] == 2020

predictors = ["wOBA", "wRC_plus", "ISO", "BABIP", "K_pct_bat", "BB_pct_bat",
              "Barrel_pct", "HardHit_pct", "BsR", "Def",
              "FIP", "xFIP", "SIERA", "K_pct_pit", "BB_pct_pit", "HR_per_9", "GB_pct"]

corr = team[predictors + ["win_pct"]].corr()["win_pct"].drop("win_pct")
print(corr.sort_values(ascending=False).round(3))

corr_no2020 = team.loc[~team["is_2020"], predictors + ["win_pct"]].corr()["win_pct"].drop("win_pct")
print(corr_no2020.sort_values(ascending=False).round(3))

team.to_csv("../data/clean/team_seasons_features.csv", index=False)