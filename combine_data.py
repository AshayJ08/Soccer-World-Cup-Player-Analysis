import pandas as pd

DATA_FOLDER = "data"

# Load datasets
stats = pd.read_csv(f"{DATA_FOLDER}/player_stats.csv")
defense = pd.read_csv(f"{DATA_FOLDER}/player_defense.csv")
passing = pd.read_csv(f"{DATA_FOLDER}/player_passing.csv")
possession = pd.read_csv(f"{DATA_FOLDER}/player_possession.csv")
shooting = pd.read_csv(f"{DATA_FOLDER}/player_shooting.csv")
gca = pd.read_csv(f"{DATA_FOLDER}/player_gca.csv")

print("Stats:", stats.shape)
print("Defense:", defense.shape)
print("Passing:", passing.shape)
print("Possession:", possession.shape)
print("Shooting:", shooting.shape)
print("GCA:", gca.shape)

# Columns we want from each dataset
defense = defense[
    [
        "player",
        "tackles",
        "tackles_won",
        "interceptions",
        "blocks",
        "clearances"
    ]
]

passing = passing[
    [
        "player",
        "passes_completed",
        "passes",
        "passes_pct",
        "pass_xa",
        "passes_into_final_third",
        "passes_into_penalty_area",
        "progressive_passes"
    ]
]

possession = possession[
    [
        "player",
        "touches",
        "dribbles_completed",
        "dribbles",
        "dribbles_completed_pct",
        "miscontrols",
        "dispossessed",
        "progressive_passes_received"
    ]
]

shooting = shooting[
    [
        "player",
        "shots",
        "shots_on_target",
        "shots_on_target_pct",
        "shots_per90",
        "shots_on_target_per90",
        "average_shot_distance",
        "npxg_per_shot",
        "xg_net",
        "npxg_net"
    ]
]

gca = gca[
    [
        "player",
        "sca",
        "sca_per90",
        "gca",
        "gca_per90"
    ]
]

# Merge everything together
df = stats.merge(defense, on="player", how="left")
df = df.merge(passing, on="player", how="left")
df = df.merge(possession, on="player", how="left")
df = df.merge(shooting, on="player", how="left")
df = df.merge(gca, on="player", how="left")

print("\nCOMBINED DATASET")
print("Shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

# Save combined dataset
df.to_csv("data/world_cup_players_combined.csv", index=False)

print("\nSaved combined dataset!")