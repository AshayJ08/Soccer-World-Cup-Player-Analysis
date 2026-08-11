import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# WORLD CUP PLAYER VISUALIZATIONS
# ============================================================

# ------------------------------------------------------------
# 1. LOAD DATA
# ------------------------------------------------------------

df = pd.read_csv("data/world_cup_players_combined.csv")

MIN_MINUTES = 180

print("=" * 60)
print("WORLD CUP PLAYER VISUALIZATIONS")
print("=" * 60)

print(f"\nTotal players: {len(df)}")
print(f"Minimum minutes for rate statistics: {MIN_MINUTES}")


# Create filtered dataset for rate statistics
rate_df = df[df["minutes"] >= MIN_MINUTES].copy()

print(f"Players meeting threshold: {len(rate_df)}")


# ============================================================
# 2. GOALS VS xG
# ============================================================

print("\nCreating Goals vs xG visualization...")

plt.figure(figsize=(10, 7))

plt.scatter(
    df["xg"],
    df["goals"],
    alpha=0.7
)

# Reference line: goals = xG
max_value = max(df["xg"].max(), df["goals"].max())

plt.plot(
    [0, max_value],
    [0, max_value],
    linestyle="--"
)

# Label notable players
top_players = df.nlargest(10, "goals")

for _, player in top_players.iterrows():
    plt.annotate(
        player["player"],
        (player["xg"], player["goals"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Goals vs Expected Goals (xG)")
plt.xlabel("Expected Goals (xG)")
plt.ylabel("Actual Goals")

plt.tight_layout()
plt.savefig("goals_vs_xg.png", dpi=300)
plt.show()


# ============================================================
# 3. GOALS PER 90 VS MINUTES
# ============================================================

print("\nCreating Goals/90 vs Minutes visualization...")

plt.figure(figsize=(10, 7))

plt.scatter(
    rate_df["minutes"],
    rate_df["goals_per90"],
    alpha=0.7
)

# Label top goal scorers
top_scorers = rate_df.nlargest(10, "goals")

for _, player in top_scorers.iterrows():
    plt.annotate(
        player["player"],
        (player["minutes"], player["goals_per90"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Goal-Scoring Efficiency vs Playing Time")
plt.xlabel("Minutes Played")
plt.ylabel("Goals per 90 Minutes")

plt.tight_layout()
plt.savefig("goals_per90_vs_minutes.png", dpi=300)
plt.show()


# ============================================================
# 4. SCA PER 90 VS MINUTES
# ============================================================

print("\nCreating SCA/90 vs Minutes visualization...")

plt.figure(figsize=(10, 7))

plt.scatter(
    rate_df["minutes"],
    rate_df["sca_per90"],
    alpha=0.7
)

# Label top creators
top_creators = rate_df.nlargest(10, "sca_per90")

for _, player in top_creators.iterrows():
    plt.annotate(
        player["player"],
        (player["minutes"], player["sca_per90"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Chance Creation Efficiency vs Playing Time")
plt.xlabel("Minutes Played")
plt.ylabel("Shot-Creating Actions per 90")

plt.tight_layout()
plt.savefig("sca_per90_vs_minutes.png", dpi=300)
plt.show()


# ============================================================
# 5. PROGRESSIVE PASSES VS MINUTES
# ============================================================

print("\nCreating Progressive Passes vs Minutes visualization...")

plt.figure(figsize=(10, 7))

plt.scatter(
    df["minutes"],
    df["progressive_passes"],
    alpha=0.7
)

# Label top progressive passers
top_passers = df.nlargest(10, "progressive_passes")

for _, player in top_passers.iterrows():
    plt.annotate(
        player["player"],
        (player["minutes"], player["progressive_passes"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Progressive Passing Volume vs Playing Time")
plt.xlabel("Minutes Played")
plt.ylabel("Progressive Passes")

plt.tight_layout()
plt.savefig("progressive_passes_vs_minutes.png", dpi=300)
plt.show()


# ============================================================
# 6. DRIBBLES VS SUCCESS RATE
# ============================================================

print("\nCreating Dribbling visualization...")

# Remove players with no recorded dribbling attempts
dribble_df = rate_df[
    rate_df["dribbles"] > 0
].copy()

plt.figure(figsize=(10, 7))

plt.scatter(
    dribble_df["dribbles_completed_pct"],
    dribble_df["dribbles_completed"],
    alpha=0.7
)

# Label top dribblers
top_dribblers = dribble_df.nlargest(10, "dribbles_completed")

for _, player in top_dribblers.iterrows():
    plt.annotate(
        player["player"],
        (
            player["dribbles_completed_pct"],
            player["dribbles_completed"]
        ),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Dribbling Volume vs Success Rate")
plt.xlabel("Dribble Completion Rate (%)")
plt.ylabel("Successful Dribbles")

plt.tight_layout()
plt.savefig("dribbling_volume_vs_success.png", dpi=300)
plt.show()


# ============================================================
# 7. FINISHED
# ============================================================

print("\n" + "=" * 60)
print("VISUALIZATIONS COMPLETE")
print("=" * 60)

print("\nCreated:")
print("- goals_vs_xg.png")
print("- goals_per90_vs_minutes.png")
print("- sca_per90_vs_minutes.png")
print("- progressive_passes_vs_minutes.png")
print("- dribbling_volume_vs_success.png")