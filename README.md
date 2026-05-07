# 🔍 Mumbai Crime Rate Analysis (2020–2024)

> A comprehensive data analysis project examining crime trends across **24 police stations** and **6 zones** in Mumbai over 5 years — uncovering which regions got safer, which got worse, and what crimes define each area.

---

## 📌 Table of Contents

- [Overview](#overview)
- [Dataset](#dataset)
- [Project Structure](#project-structure)
- [Key Findings](#key-findings)
- [Analysis Sections](#analysis-sections)
- [Charts & Visualizations](#charts--visualizations)
- [Getting Started](#getting-started)
- [Requirements](#requirements)
- [Usage](#usage)
- [Interactive Query System](#interactive-query-system)
- [Contributing](#contributing)

---

## Overview

This project analyzes **41,735 FIR (First Information Report) records** across Mumbai's police stations from 2020 to 2024. It answers questions like:

- 📈 Which police station areas saw crime **increase** the most?
- 📉 Which areas saw the most **significant decline**?
- 🔪 What is the **most frequent crime** in each locality?
- 🌙 **When** do crimes happen — morning, afternoon, or night?
- 🧑‍⚖️ What is the **case solve rate** for different crime types?
- 🗺️ How do crimes vary **zone by zone** across the city?

---

## Dataset

**File:** `data/mumbai_crime_data.csv`

| Column | Description |
|---|---|
| `FIR_Number` | Unique FIR identifier (e.g. `MUM-2020-100001`) |
| `Year` | Year of incident (2020–2024) |
| `Month` / `Month_Name` | Month of incident |
| `Day` / `Hour` | Day and hour of incident |
| `Shift` | Morning / Afternoon / Night |
| `Police_Station` | Reporting police station (24 stations) |
| `Zone` | One of 6 Mumbai police zones |
| `Latitude` / `Longitude` | Approximate geo-coordinates |
| `Crime_Type` | One of 17 crime categories |
| `Crime_Category` | Violent / Property / Financial / Narcotics & Arms |
| `Case_Status` | Solved / Unsolved |
| `Victim_Gender` | Male / Female / Unknown |
| `Victim_Age_Group` | Minor / Young Adult / Adult / Senior |
| `Accused_Arrested` | Yes / No / Absconding |

**Coverage:**
- 🏢 **24 Police Stations** across Mumbai
- 🗺️ **6 Zones**: South Mumbai, Central, East, West Suburbs, North Suburbs, East Suburbs
- 📅 **5 Years**: 2020, 2021, 2022, 2023, 2024
- 🚨 **17 Crime Types**: Theft, Robbery, Cybercrime, Drug Trafficking, Murder, and more
- 📋 **41,735 total FIR records**

---

## Project Structure

```
mumbai-crime-analysis/
│
├── 📄 README.md                    ← You are here
├── 📄 requirements.txt             ← Python dependencies
├── 📄 .gitignore
│
├── 🐍 mumbai_crime_analysis.py     ← Main analysis script (14 sections)
│
├── 📁 data/
│   └── mumbai_crime_data.csv       ← Full dataset (41,735 records)
│
├── 📁 charts/                      ← Auto-generated visualizations
│   ├── 01_citywide_yearly_trend.png
│   ├── 02_zone_yearly_trend.png
│   ├── 03_zone_total_crimes.png
│   ├── 04_station_crime_change.png
│   ├── 05_crime_category_breakdown.png
│   ├── 06_monthly_seasonality.png
│   ├── 07_shift_hour_analysis.png
│   ├── 08_solve_rate.png
│   ├── 09_victim_demographics.png
│   ├── 10_arrest_rate_by_zone.png
│   ├── 11_heatmap_crime_station.png
│   └── 12_top5_dangerous_vs_safest.png
│
└── 📁 notebooks/
    └── (Jupyter notebooks — coming soon)
```

---

## Key Findings

### 📈 Stations Where Crime Increased (2020 → 2024)

| Police Station | Zone | Change |
|---|---|---|
| Malad | Zone V – North Suburbs | **+30.4%** |
| Govandi | Zone III – East Mumbai | **+22.1%** |
| Ghatkopar | Zone VI – East Suburbs | **+17.6%** |
| Kurla | Zone III – East Mumbai | **+17.0%** |
| Andheri | Zone IV – West Suburbs | **+16.6%** |

### 📉 Stations Where Crime Decreased (2020 → 2024)

| Police Station | Zone | Change |
|---|---|---|
| Malabar Hill | Zone II – Central Mumbai | **−31.6%** |
| Colaba | Zone I – South Mumbai | **−23.0%** |
| Juhu | Zone IV – West Suburbs | **−22.2%** |
| Marine Lines | Zone I – South Mumbai | **−16.4%** |
| Mulund | Zone VI – East Suburbs | **−15.5%** |

### 🔪 Most Frequent Crime by Zone

| Zone | Dominant Crime |
|---|---|
| Zone I – South Mumbai | Theft |
| Zone II – Central Mumbai | Theft |
| Zone III – East Mumbai | **Drug Trafficking** |
| Zone IV – West Suburbs | **Cybercrime** |
| Zone V – North Suburbs | **Vehicle Theft** |
| Zone VI – East Suburbs | Theft |

### 🏆 Top 5 Most Crime-Prone Stations (Avg per year)
1. **Andheri** — 564 FIRs/yr
2. **Kurla** — 526 FIRs/yr
3. **Ghatkopar** — 484 FIRs/yr
4. **Malad** — 464 FIRs/yr
5. **Dharavi** — 462 FIRs/yr

### 🟢 Top 5 Safest Stations (Avg per year)
1. **Malabar Hill** — 128 FIRs/yr
2. **Cuffe Parade** — 158 FIRs/yr
3. **Juhu** — 167 FIRs/yr
4. **Mulund** — 241 FIRs/yr
5. **Versova** — 246 FIRs/yr

---

## Analysis Sections

The main script `mumbai_crime_analysis.py` is organized into **14 analytical sections**:

| # | Section | Description |
|---|---|---|
| 1 | **Data Loading & Overview** | Shape, columns, null check, sample rows |
| 2 | **City-wide Yearly Trend** | Total FIRs per year with YoY % change |
| 3 | **Zone-Level Analysis** | Crime counts and trends per zone |
| 4 | **Station Crime Change** | % increase/decrease per station (2020→2024) |
| 5 | **Top Crime per Station** | Most frequent crime type at each station |
| 6 | **Crime Category Breakdown** | Violent / Property / Financial / Narcotics by year |
| 7 | **Monthly Seasonality** | Which months see the most crime |
| 8 | **Time-of-Day Analysis** | Shift distribution + Hour × Crime heatmap |
| 9 | **Case Solve Rate** | % of cases solved per crime type |
| 10 | **Victim Demographics** | Gender and age group distributions |
| 11 | **Arrest Rate by Zone** | % of accused arrested per zone |
| 12 | **Crime × Station Heatmap** | Full cross-tab heatmap visualization |
| 13 | **YoY % Change Table** | Year-over-year change per station (all years) |
| 14 | **Top 5 Dangerous vs Safest** | Ranked stations by average annual crime volume |

---

## Charts & Visualizations

All charts are auto-generated into the `charts/` folder when you run the script.

| Chart | Preview |
|---|---|
| Station Crime Change (2020→2024) | `charts/04_station_crime_change.png` |
| Crime × Station Heatmap | `charts/11_heatmap_crime_station.png` |
| City-wide Yearly Trend | `charts/01_citywide_yearly_trend.png` |
| Top 5 Dangerous vs Safest | `charts/12_top5_dangerous_vs_safest.png` |
| Solve Rate by Crime Type | `charts/08_solve_rate.png` |
| Zone Yearly Trend | `charts/02_zone_yearly_trend.png` |

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/mumbai-crime-analysis.git
cd mumbai-crime-analysis
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the analysis

```bash
python mumbai_crime_analysis.py
```

Charts will be saved to the `charts/` folder automatically.

---

## Requirements

```
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
plotly>=5.14.0
```

Install all at once:

```bash
pip install -r requirements.txt
```

> **Python version**: 3.9 or above recommended.

---

## Usage

### Run the full analysis
```bash
python mumbai_crime_analysis.py
```

### Use the built-in query function
At the bottom of the script, a `query()` function lets you ask natural language questions:

```python
query("Which stations saw crime increase?")
query("What is the top crime in Dharavi?")
query("Top stations for Drug Trafficking")
query("Which stations are the safest?")
query("Where did crime decrease the most?")
```

---

## Interactive Query System

The script includes a lightweight keyword-based query engine:

```python
# Ask about a specific station
query("What is the top crime in Andheri?")
# → Andheri — Top 3 crimes:
#    Cybercrime          385
#    Fraud / Cheating    364
#    Theft               353
#    Trend (2020→2024): 📈 Increasing

# Ask about a crime type
query("Top stations for Drug Trafficking")
# → Kurla: 371  |  Govandi: 308  |  Ghatkopar: 285 ...

# Ask about trends
query("Which stations are the safest?")
# → Malabar Hill, Cuffe Parade, Juhu ...
```

---

## Tech Stack

| Tool | Purpose |
|---|---|
| `pandas` | Data manipulation and aggregation |
| `numpy` | Numerical operations |
| `matplotlib` | Core charting library |
| `seaborn` | Statistical heatmaps and styling |
| `plotly` | Interactive visualizations (optional extension) |

---

## Disclaimer

> ⚠️ The dataset used in this project is **synthetically generated** based on realistic Mumbai police station layouts, zone structures, and plausible crime distribution patterns. It is intended purely for **educational and portfolio purposes** and does **not** represent actual crime statistics from Mumbai Police or any government body.

---

## Contributing

Pull requests are welcome! If you'd like to extend this project, here are some ideas:

- [ ] Add a Jupyter Notebook version with inline charts
- [ ] Build a Streamlit / Dash interactive dashboard
- [ ] Integrate real open-source crime data (if/when available)
- [ ] Add geo-mapping with Folium or Plotly Maps
- [ ] Add ML-based crime prediction model

---

## License

This project is licensed under the **MIT License** — free to use, modify, and distribute with attribution.

---

<p align="center">
  Made with ❤️ for data-driven insights into urban safety in Mumbai
</p>
