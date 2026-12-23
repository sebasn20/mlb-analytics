import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

team = pd.read_csv("../data/clean/team_seasons_features.csv")

predictors = ["wOBA", "wRC_plus", "ISO", "BABIP", "K_pct_bat", "BB_pct_bat",
              "Barrel_pct", "HardHit_pct", "BsR", "Def",
              "FIP", "xFIP", "SIERA", "K_pct_pit", "BB_pct_pit", "HR_per_9", "GB_pct"]

print(team.shape)

print(team[["run_diff", "pythag_win_pct"]].corrwith(team["win_pct"]).round(3))

no2020 = team[~team["is_2020"]]
print(no2020[["run_diff", "pythag_win_pct"]].corrwith(no2020["win_pct"]).round(3))

corr_matrix = team[predictors + ["win_pct"]].corr()

plt.figure(figsize=(11, 9))
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap="coolwarm", vmin=-1, vmax=1)
plt.title("Correlation of team stats and win%, 2015-2025")
plt.tight_layout()
plt.savefig("../images/q1_correlation_heatmap.png", dpi=150)
plt.close()