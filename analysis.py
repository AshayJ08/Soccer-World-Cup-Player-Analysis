
import pandas as pd

# Load our combined dataset
df = pd.read_csv("data/world_cup_players_combined.csv")

print("=" * 60)
print("WORLD CUP PLAYER ANALYSIS")
print("=" * 60)

# SETTINGS

# Minimum playing time for rate-dependent statistics
# This prevents very small samples from dominating rankings.
MIN_MINUTES = 180

# Dataset used for rate-based analysis
df_rate = df[df["minutes"] >= MIN_MINUTES].copy()


# 1. BASIC INFORMATION

print("\nDATASET INFORMATION")
print("-" * 60)

print("Total players:", len(df))
print("Columns:", len(df.columns))
print("Minimum minutes for rate statistics:", MIN_MINUTES)
print("Players meeting minutes threshold:", len(df_rate))

print("\nPlayers by position:")
print(df["position"].value_counts())


# 2. TOP GOAL SCORERS

print("\nTOP 10 GOAL SCORERS")
print("-" * 60)

# Total goals = volume statistic

top_goals = df[
    ["player", "position", "team", "games", "minutes", "goals"]
].sort_values(
    "goals",
    ascending=False
).head(10)

print(top_goals.to_string(index=False))


# 3. TOP ASSIST PROVIDERS

print("\nTOP 10 ASSIST PROVIDERS")
print("-" * 60)

# Total assists = volume statistic
top_assists = df[
    ["player", "position", "team", "games", "minutes", "assists"]
].sort_values(
    "assists",
    ascending=False
).head(10)

print(top_assists.to_string(index=False))


# 4. TOP GOALS PER 90

print("\nTOP 10 GOALS PER 90")
print("-" * 60)

# Goals per 90 = rate statistic
# Apply minimum minutes threshold.
top_goals_per90 = df_rate[
    [
        "player",
        "position",
        "team",
        "minutes",
        "goals",
        "goals_per90"
    ]
].sort_values(
    "goals_per90",
    ascending=False
).head(10)

print(top_goals_per90.to_string(index=False))


# 5. TOP EXPECTED GOALS

print("\nTOP 10 xG")
print("-" * 60)

# Total xG is a volume statistic.
# Keep the full dataset.
top_xg = df[
    [
        "player",
        "position",
        "team",
        "minutes",
        "goals",
        "xg"
    ]
].sort_values(
    "xg",
    ascending=False
).head(10)

print(top_xg.to_string(index=False))


# 6. TOP CHANCE CREATORS

print("\nTOP 10 SHOT-CREATING ACTIONS")
print("-" * 60)

# SCA per 90 = rate statistic
# Apply minimum minutes threshold.
top_sca = df_rate[
    [
        "player",
        "position",
        "team",
        "minutes",
        "sca",
        "sca_per90"
    ]
].sort_values(
    "sca_per90",
    ascending=False
).head(10)

print(top_sca.to_string(index=False))


# 7. TOP PASSERS

print("\nTOP 10 PROGRESSIVE PASSERS")
print("-" * 60)

# Progressive passes = volume statistic
# Keep the full dataset.
top_progressive = df[
    [
        "player",
        "position",
        "team",
        "minutes",
        "progressive_passes"
    ]
].sort_values(
    "progressive_passes",
    ascending=False
).head(10)

print(top_progressive.to_string(index=False))


# 8. TOP DRIBBLERS

print("\nTOP 10 DRIBBLERS")
print("-" * 60)

# Dribbles completed = volume statistic

top_dribblers = df[
    [
        "player",
        "position",
        "team",
        "minutes",
        "dribbles_completed",
        "dribbles_completed_pct"
    ]
].sort_values(
    "dribbles_completed",
    ascending=False
).head(10)

print(top_dribblers.to_string(index=False))


# 9. BEST FINISHERS

print("\nTOP 10 xG OVERPERFORMERS")
print("-" * 60)

# Goals - xG can be heavily affected by small samples.
# Apply the minimum minutes threshold.
df_rate["goals_minus_xg"] = (
    df_rate["goals"] - df_rate["xg"]
)

top_finishers = df_rate[
    [
        "player",
        "position",
        "team",
        "minutes",
        "goals",
        "xg",
        "goals_minus_xg"
    ]
].sort_values(
    "goals_minus_xg",
    ascending=False
).head(10)

print(top_finishers.to_string(index=False))

# 10. MOST MINUTES

print("\nTOP 10 PLAYERS BY MINUTES")
print("-" * 60)

top_minutes = df[
    [
        "player",
        "position",
        "team",
        "minutes",
        "games_starts"
    ]
].sort_values(
    "minutes",
    ascending=False
).head(10)

print(top_minutes.to_string(index=False))


# 11. ANALYSIS SUMMARY

print("\n" + "=" * 60)
print("ANALYSIS SUMMARY")
print("=" * 60)

print(f"""
Rate-based statistics use a minimum threshold of {MIN_MINUTES} minutes.

Total players: {len(df)}
Players with >= {MIN_MINUTES} minutes: {len(df_rate)}

This threshold is used for:
- Goals per 90
- Shot-creating actions per 90
- xG overperformance

Volume statistics use the full dataset:
- Goals
- Assists
- xG
- Progressive passes
- Dribbles completed
- Total minutes
""")
