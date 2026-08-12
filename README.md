# 2022 FIFA World Cup Player Analysis

An exploratory data analysis project examining player performance at the **2022 FIFA World Cup** using multiple statistical datasets.

The goal of this project is to identify high-performing players across different areas of the game and investigate how metrics such as goals, expected goals (xG), shot creation, progressive passing, and dribbling can be used to evaluate player performance.

---

## Project Overview

Football performance cannot be evaluated effectively using goals and assists alone. Different positions have different responsibilities, and players who receive limited playing time can produce misleading per-90 statistics.

This project combines multiple player-level datasets to investigate:

* Who scored the most goals?
* Who provided the most assists?
* Which players had the highest goals-per-90 rates?
* Which players generated the most expected goals (xG)?
* Which players created the most shots for their teams?
* Who were the most effective progressive passers?
* Which players completed the most dribbles?
* Which players scored significantly more goals than expected?
* How does playing time affect rate-based statistics?

A minimum playing-time threshold is used for rate-based analysis to reduce the effect of extremely small sample sizes.

---

## Research Question

> **Which players performed best at the 2022 FIFA World Cup, and what statistical characteristics separated high-performing players from the rest?**

Rather than relying on a single statistic, this project examines multiple dimensions of player performance.

---

##  Dataset

The project uses player statistics from the **2022 FIFA World Cup**.

The original data is divided into multiple CSV files covering different aspects of player performance:

* `player_stats.csv` — goals, assists, xG, playing time, and other basic statistics
* `player_defense.csv` — tackles, interceptions, blocks, clearances, and defensive actions
* `player_gca.csv` — shot-creating actions (SCA) and goal-creating actions (GCA)
* `player_keepers.csv` — goalkeeper saves, clean sheets, goals against, and related statistics
* `player_keepersadv.csv` — advanced goalkeeper statistics
* `player_misc.csv` — miscellaneous statistics including fouls, aerials, recoveries, and cards
* `player_passing.csv` — passing volume, accuracy, progressive passes, and assists
* `player_passing_types.csv` — through balls, crosses, switches, corners, and other passing types
* `player_playingtime.csv` — minutes, starts, substitutions, and team performance while players were on the field
* `player_possession.csv` — touches, dribbling, dispossessions, and progressive receptions
* `player_shooting.csv` — shots, shots on target, goals, xG, and shooting efficiency

These datasets are combined using `combine_data.py` into:

```text
data/world_cup_players_combined.csv
```

The final combined dataset contains:

* **680 players**
* **63 variables**

---

## Technologies Used

* **Python**
* **Pandas** — data manipulation and analysis
* **Matplotlib** — data visualization
* **Git / GitHub** — version control and project management
* **VS Code** — development environment

---

## Data Preparation

The project combines multiple player-statistic datasets using the player's name and other identifying information.

The resulting dataset contains statistics covering:

* Scoring
* Assists
* Expected goals
* Passing
* Progressive passing
* Dribbling
* Possession
* Shot creation
* Defense
* Playing time
* Goalkeeping

Missing values were identified during the data-cleaning process.

Most missing values occur in advanced metrics such as xG and shot-creating statistics and are relatively small compared with the total dataset.

---

## Playing-Time Threshold

One of the major analytical issues with football statistics is small sample size.

For example, a player who plays only 10 minutes and scores one goal would have:

```text
9.00 goals per 90
```

That does not necessarily mean the player is a better scorer than someone who played 600 minutes.

To reduce this problem, this project uses a minimum threshold of:

> **180 minutes played**

for rate-based analysis.

### Rate-based statistics affected by the threshold

* Goals per 90
* Shot-creating actions per 90
* xG overperformance

Players below the threshold are excluded from these rankings.

The threshold leaves:

**334 of 680 players**

eligible for the rate-based analysis.

### Volume statistics

Volume-based statistics use the complete dataset because they measure total production:

* Goals
* Assists
* xG
* Progressive passes
* Dribbles completed
* Total minutes

This distinction helps prevent players with extremely small samples from dominating rate-based rankings.

---

# Analysis

## 1. Top Goal Scorers

The leading goal scorers of the tournament included:

| Player         | Team      | Goals |
| -------------- | --------- | ----: |
| Kylian Mbappé  | France    |     8 |
| Lionel Messi   | Argentina |     7 |
| Julián Álvarez | Argentina |     4 |
| Olivier Giroud | France    |     4 |
| Enner Valencia | Ecuador   |     3 |

Kylian Mbappé led the tournament with **8 goals**, while Lionel Messi finished with **7**.

---

## 2. Top Assist Providers

The leading assist providers included:

| Player            | Team      | Assists |
| ----------------- | --------- | ------: |
| Harry Kane        | England   |       3 |
| Ivan Perišić      | Croatia   |       3 |
| Bruno Fernandes   | Portugal  |       3 |
| Antoine Griezmann | France    |       3 |
| Lionel Messi      | Argentina |       3 |

Several players tied with three assists, demonstrating that creative contribution was distributed among multiple teams and positions.

---

## 3. Goals per 90

After applying the 180-minute minimum, the leading goals-per-90 players included:

| Player         | Team      | Minutes | Goals/90 |
| -------------- | --------- | ------: | -------: |
| Álvaro Morata  | Spain     |     185 |     1.46 |
| Kylian Mbappé  | France    |     598 |     1.20 |
| Enner Valencia | Ecuador   |     255 |     1.06 |
| Bukayo Saka    | England   |     288 |     0.94 |
| Lionel Messi   | Argentina |     690 |     0.91 |

This illustrates why rate statistics should be interpreted alongside playing time.

Álvaro Morata had a higher goals-per-90 rate than Mbappé, but Mbappé's much larger sample and higher total goal output provide additional context.

---

## 4. Expected Goals (xG)

Expected goals estimates the quality and quantity of a player's scoring opportunities.

The leading players by total xG included:

| Player             | Team      | Goals |  xG |
| ------------------ | --------- | ----: | --: |
| Lionel Messi       | Argentina |     7 | 6.6 |
| Kylian Mbappé      | France    |     8 | 5.2 |
| Olivier Giroud     | France    |     4 | 3.4 |
| Robert Lewandowski | Poland    |     2 | 2.9 |
| Neymar             | Brazil    |     2 | 2.7 |

Messi led the tournament in total xG and also exceeded his expected goal total by a small margin.

---

## 5. Shot-Creating Actions

Shot-Creating Actions (SCA) measure actions that directly contribute to a shot.

After applying the 180-minute minimum, some of the leading players by SCA per 90 included:

| Player         | Team      | Minutes | SCA/90 |
| -------------- | --------- | ------: | -----: |
| Rodrygo        | Brazil    |     181 |   9.54 |
| Jamal Musiala  | Germany   |     258 |   7.67 |
| Kylian Mbappé  | France    |     598 |   7.29 |
| Hirving Lozano | Mexico    |     252 |   7.14 |
| Ángel Di María | Argentina |     288 |   6.77 |

This metric provides a different perspective from goals because it measures a player's involvement in creating shooting opportunities.

---

## 6. Progressive Passing

Progressive passes measure passes that significantly advance the ball toward the opponent's goal.

The leaders by total progressive passes included:

| Player              | Team      | Progressive Passes |
| ------------------- | --------- | -----------------: |
| Luka Modrić         | Croatia   |                 61 |
| Lionel Messi        | Argentina |                 49 |
| Aurélien Tchouaméni | France    |                 37 |
| Pedri               | Spain     |                 33 |
| Luke Shaw           | England   |                 31 |

Luka Modrić led the tournament in progressive passes, highlighting a different type of elite performance from the goal-scoring leaders.

---

## 7. Dribbling

The leading players in completed dribbles included:

| Player         | Team      | Completed Dribbles |
| -------------- | --------- | -----------------: |
| Kylian Mbappé  | France    |                 25 |
| Jamal Musiala  | Germany   |                 19 |
| Lionel Messi   | Argentina |                 15 |
| Sofiane Boufal | Morocco   |                 14 |
| Ángel Di María | Argentina |                 13 |

Mbappé led the tournament in completed dribbles while also ranking highly in goals and shot creation.

---

## 8. Goals vs. Expected Goals

To examine finishing performance, the project calculates:

```text
Goals − xG
```

A positive value indicates that a player scored more goals than expected based on their chances.

The largest positive differences among players meeting the playing-time threshold included:

| Player        | Goals |  xG | Goals − xG |
| ------------- | ----: | --: | ---------: |
| Kylian Mbappé |     8 | 5.2 |       +2.8 |
| Cody Gakpo    |     3 | 0.3 |       +2.7 |
| Bukayo Saka   |     3 | 0.6 |       +2.4 |
| Álvaro Morata |     3 | 1.4 |       +1.6 |
| Ritsu Doan    |     2 | 0.5 |       +1.5 |

This metric should not automatically be interpreted as proof that a player is a better finisher. A large positive difference can also result from a small sample, unusual finishing performance, or limitations in the underlying xG model.

---

# Visualizations

The project currently includes five visualizations.

### Goals vs. Expected Goals

![Goals vs xG](goals_vs_xg.png)

This visualization compares actual goals with expected goals and highlights players who significantly exceeded or fell below their expected scoring output.

---

### Goals per 90 vs. Minutes Played

![Goals per 90 vs Minutes](goals_per90_vs_minutes.png)

This visualization demonstrates the relationship between scoring rate and playing time and helps illustrate why small samples can produce extreme per-90 statistics.

---

### Shot-Creating Actions per 90 vs. Minutes

![SCA per 90 vs Minutes](sca_per90_vs_minutes.png)

This compares shot creation rates with playing time.

---

### Progressive Passes vs. Minutes

![Progressive Passes vs Minutes](progressive_passes_vs_minutes.png)

This visualization examines how progressive passing volume relates to playing time.

---

### Dribbling Volume vs. Success

![Dribbling Volume vs Success](dribbling_volume_vs_success.png)

This compares completed dribbles with dribbling success rate.

---

# 📁 Project Structure

```text
Soccer-World-Cup-Player-Analysis/
│
├── data/
│   ├── player_data_description.json
│   ├── player_defense.csv
│   ├── player_gca.csv
│   ├── player_keepers.csv
│   ├── player_keepersadv.csv
│   ├── player_misc.csv
│   ├── player_passing.csv
│   ├── player_passing_types.csv
│   ├── player_playingtime.csv
│   ├── player_possession.csv
│   ├── player_shooting.csv
│   ├── player_stats.csv
│   └── world_cup_players_combined.csv
│
├── analysis.py
├── combine_data.py
├── visualizations.py
├── test.py
│
├── goals_vs_xg.png
├── goals_per90_vs_minutes.png
├── sca_per90_vs_minutes.png
├── progressive_passes_vs_minutes.png
├── dribbling_volume_vs_success.png
│
├── .gitignore
└── README.md
```

---

# ▶️ How to Run

## 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Soccer-World-Cup-Player-Analysis
```

## 2. Create a virtual environment

```bash
python -m venv .venv
```

## 3. Activate the virtual environment

### Windows PowerShell

```powershell
.venv\Scripts\Activate.ps1
```

## 4. Install dependencies

```bash
pip install pandas matplotlib
```

## 5. Run the data combination script

```bash
python combine_data.py
```

This creates:

```text
data/world_cup_players_combined.csv
```

## 6. Run the analysis

```bash
python analysis.py
```

## 7. Generate visualizations

```bash
python visualizations.py
```

---

# 🔬 Methodology Notes

Several considerations are important when interpreting this analysis.

### Playing time

Players with limited minutes can produce misleading rate statistics. A 180-minute minimum is therefore used for selected rate-based analyses.

### Position

Players have different responsibilities depending on their position. A midfielder, defender, forward, and goalkeeper should not necessarily be evaluated using the same performance criteria.

Future versions of this project will incorporate more position-specific comparisons.

### Sample size

The 2022 World Cup consists of a relatively small number of matches. Tournament-level statistics should therefore not automatically be interpreted as evidence of long-term player quality.

### xG

Expected goals is a model-based estimate rather than a measurement of actual goals. Differences between goals and xG should therefore be interpreted as performance relative to expected scoring output, not as a definitive measure of finishing ability.

---

# 🚀 Future Improvements

Planned improvements include:

* [ ] Create position-specific player rankings
* [ ] Normalize additional statistics on a per-90 basis
* [ ] Build a multi-metric player rating system
* [ ] Compare players against others at the same position
* [ ] Add defensive player analysis
* [ ] Add goalkeeper analysis
* [ ] Investigate relationships between playing time and performance
* [ ] Build an interactive player comparison dashboard
* [ ] Add more advanced statistical analysis
* [ ] Improve visualization design
* [ ] Add automated data-cleaning and validation
* [ ] Explore whether player performance metrics can predict tournament success

---

# Current Project Status

**Stage:** Exploratory Data Analysis

The project currently focuses on data collection, cleaning, dataset integration, descriptive statistics, playing-time controls, and exploratory visualization.

The next stage will move beyond basic rankings toward **position-specific evaluation and multi-metric player performance analysis**.

---

## Author

**Ashay Joshi**

This project was created as a portfolio project to develop practical skills in:

* Data analysis
* Python
* Pandas
* Data visualization
* Statistical reasoning
* Git/GitHub
* Sports analytics
