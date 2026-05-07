"""
============================================================
  MUMBAI CRIME RATE ANALYSIS — 2020 to 2024
  Covers 24 Police Stations across 6 Zones
============================================================
  Sections:
  1.  Data Loading & Overview
  2.  City-wide Yearly Trend
  3.  Region / Zone-level Analysis
  4.  Station-level: Crime Increase vs Decrease
  5.  Most Frequent Crime per Station
  6.  Crime Category Breakdown
  7.  Month / Seasonal Analysis
  8.  Time-of-day (Shift) Analysis
  9.  Case Solve Rate Analysis
  10. Victim Demographics
  11. Arrest Rate Analysis
  12. Heatmap — Crime Type × Police Station
  13. YoY % Change per Station
  14. Top 5 Dangerous & Safest Stations
============================================================
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("TkAgg")          # ← interactive backend: opens each chart in its own window
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings

try:
    from tabulate import tabulate
    HAS_TABULATE = True
except ImportError:
    HAS_TABULATE = False

warnings.filterwarnings("ignore")

# ── Styling ────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#0f1117",
    "axes.facecolor":   "#1a1d2e",
    "axes.edgecolor":   "#3a3d52",
    "axes.labelcolor":  "#c9d1d9",
    "xtick.color":      "#c9d1d9",
    "ytick.color":      "#c9d1d9",
    "text.color":       "#c9d1d9",
    "grid.color":       "#2d3147",
    "grid.linestyle":   "--",
    "grid.alpha":       0.5,
    "font.family":      "DejaVu Sans",
    "axes.titlesize":   13,
    "axes.labelsize":   11,
})

PALETTE = ["#58a6ff","#f97316","#22d3ee","#a78bfa","#34d399","#fb923c","#e879f9","#facc15"]
ZONE_COLORS = {
    "Zone I – South Mumbai":    "#58a6ff",
    "Zone II – Central Mumbai": "#f97316",
    "Zone III – East Mumbai":   "#fb7185",
    "Zone IV – West Suburbs":   "#34d399",
    "Zone V – North Suburbs":   "#a78bfa",
    "Zone VI – East Suburbs":   "#facc15",
}

# ── Helpers ────────────────────────────────────────────────
DIVIDER = "=" * 62

def section(n, title):
    print(f"\n{DIVIDER}")
    print(f"  {n}. {title}")
    print(DIVIDER)

def pretty(df_or_series, title=None):
    """Print a DataFrame / Series with tabulate if available, else fallback."""
    if title:
        print(f"\n  ▶  {title}")
    if isinstance(df_or_series, pd.Series):
        df_or_series = df_or_series.reset_index()
        df_or_series.columns = ["Category", "Count"]
    if HAS_TABULATE:
        print(tabulate(df_or_series, headers="keys", tablefmt="rounded_outline",
                       showindex=False, numalign="right"))
    else:
        print(df_or_series.to_string(index=False))

def show(fig, title=""):
    """Show the figure in an interactive window and keep it open."""
    if title:
        fig.canvas.manager.set_window_title(title)
    plt.tight_layout()
    plt.show(block=False)   # non-blocking → script continues while window stays open
    plt.pause(0.1)

# ═══════════════════════════════════════════════════════════
# 1. LOAD DATA
# ═══════════════════════════════════════════════════════════
section(1, "LOADING & OVERVIEW")

df = pd.read_csv(r"C:\Users\Shrisai Halankar\Desktop\mumbai_crime_data.csv")

overview = {
    "Total FIRs":       f"{len(df):,}",
    "Years covered":    str(sorted(df["Year"].unique())),
    "Police stations":  df["Police_Station"].nunique(),
    "Zones":            df["Zone"].nunique(),
    "Crime types":      df["Crime_Type"].nunique(),
}
for k, v in overview.items():
    print(f"  {k:<22}: {v}")

print(f"\n  Columns : {df.columns.tolist()}")
print(f"\n  Missing values:")
missing = df.isnull().sum()
if missing.sum() == 0:
    print("  None ✔")
else:
    print(missing[missing > 0].to_string())

pretty(df.head(5), "Sample rows")

# ═══════════════════════════════════════════════════════════
# 2. CITY-WIDE YEARLY TREND
# ═══════════════════════════════════════════════════════════
section(2, "CITY-WIDE YEARLY TREND")

yearly = df.groupby("Year").size().reset_index(name="Total_Crimes")
yearly["YoY_Change_%"] = yearly["Total_Crimes"].pct_change().mul(100).round(2)
pretty(yearly)

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(yearly["Year"], yearly["Total_Crimes"], marker="o", linewidth=2.5,
        color="#58a6ff", markersize=8)
for _, r in yearly.iterrows():
    ax.annotate(f"{int(r['Total_Crimes']):,}", (r["Year"], r["Total_Crimes"]),
                textcoords="offset points", xytext=(0, 10),
                ha="center", fontsize=9, color="#c9d1d9")
ax.set(title="Mumbai — Total Crimes Reported (2020–2024)",
       xlabel="Year", ylabel="Number of FIRs")
ax.xaxis.set_major_locator(mticker.MultipleLocator(1))
ax.grid(True)
show(fig, "2 · City-wide Yearly Trend")

# ═══════════════════════════════════════════════════════════
# 3. ZONE-LEVEL TREND
# ═══════════════════════════════════════════════════════════
section(3, "ZONE-LEVEL YEARLY TREND")

zone_year  = df.groupby(["Zone","Year"]).size().reset_index(name="Crimes")
zone_total = df.groupby("Zone").size().reset_index(name="Total").sort_values("Total", ascending=False)
pretty(zone_total, "Total crimes by zone")

# Trend lines
fig, ax = plt.subplots(figsize=(11, 5))
for zone, grp in zone_year.groupby("Zone"):
    ax.plot(grp["Year"], grp["Crimes"], marker="o", linewidth=2,
            label=zone.replace(" – ", "\n"), color=ZONE_COLORS.get(zone, "#fff"))
ax.set(title="Crime Trend by Zone (2020–2024)", xlabel="Year", ylabel="FIRs")
ax.legend(fontsize=7.5, loc="upper right", framealpha=0.3)
ax.xaxis.set_major_locator(mticker.MultipleLocator(1))
ax.grid(True)
show(fig, "3a · Zone Yearly Trend")

# Horizontal bar
fig, ax = plt.subplots(figsize=(9, 4))
bars = ax.barh(zone_total["Zone"], zone_total["Total"],
               color=[ZONE_COLORS.get(z, "#58a6ff") for z in zone_total["Zone"]])
for bar in bars:
    ax.text(bar.get_width() + 100, bar.get_y() + bar.get_height()/2,
            f"{int(bar.get_width()):,}", va="center", fontsize=9)
ax.set(title="Total Crimes by Zone (2020–2024)", xlabel="Total FIRs")
ax.invert_yaxis()
ax.grid(True, axis="x")
show(fig, "3b · Zone Total Crimes")

# ═══════════════════════════════════════════════════════════
# 4. STATION-LEVEL: INCREASE vs DECREASE
# ═══════════════════════════════════════════════════════════
section(4, "STATIONS — CRIME INCREASE vs DECREASE (2020→2024)")

station_year = df.groupby(["Police_Station","Year"]).size().reset_index(name="Crimes")
first_year   = station_year[station_year["Year"]==2020][["Police_Station","Crimes"]].rename(columns={"Crimes":"C2020"})
last_year    = station_year[station_year["Year"]==2024][["Police_Station","Crimes"]].rename(columns={"Crimes":"C2024"})
change_df    = first_year.merge(last_year, on="Police_Station")
change_df["Change_%"]  = ((change_df["C2024"] - change_df["C2020"]) / change_df["C2020"] * 100).round(1)
change_df["Direction"] = change_df["Change_%"].apply(lambda x: "Increased ▲" if x > 0 else "Decreased ▼")
change_df    = change_df.merge(df[["Police_Station","Zone"]].drop_duplicates(), on="Police_Station")
change_df    = change_df.sort_values("Change_%")

pretty(change_df[change_df["Direction"]=="Decreased ▼"]
       [["Police_Station","Zone","C2020","C2024","Change_%"]], "Stations with DECREASED crime")
pretty(change_df[change_df["Direction"]=="Increased ▲"]
       [["Police_Station","Zone","C2020","C2024","Change_%"]], "Stations with INCREASED crime")

colors = ["#34d399" if d=="Decreased ▼" else "#fb7185" for d in change_df["Direction"]]
fig, ax = plt.subplots(figsize=(10, 8))
bars = ax.barh(change_df["Police_Station"], change_df["Change_%"], color=colors)
ax.axvline(0, color="#c9d1d9", linewidth=1)
for bar, val in zip(bars, change_df["Change_%"]):
    xpos = bar.get_width() + 0.3 if val >= 0 else bar.get_width() - 0.3
    ax.text(xpos, bar.get_y()+bar.get_height()/2,
            f"{val:+.1f}%", va="center", ha="left" if val>=0 else "right", fontsize=8)
ax.set(title="Crime Rate Change per Police Station (2020 → 2024)",
       xlabel="% Change in Reported Crimes")
ax.grid(True, axis="x")
show(fig, "4 · Station Crime Change")

# ═══════════════════════════════════════════════════════════
# 5. MOST FREQUENT CRIME PER STATION
# ═══════════════════════════════════════════════════════════
section(5, "MOST FREQUENT CRIME TYPE PER STATION")

top_crime = (df.groupby(["Police_Station","Crime_Type"])
               .size().reset_index(name="Count")
               .sort_values("Count", ascending=False)
               .groupby("Police_Station").first()
               .reset_index()
               .rename(columns={"Crime_Type":"Top_Crime","Count":"Occurrences"}))
top_crime = top_crime.merge(df[["Police_Station","Zone"]].drop_duplicates(), on="Police_Station")
top_crime = top_crime.sort_values(["Zone","Occurrences"], ascending=[True,False])
pretty(top_crime[["Police_Station","Zone","Top_Crime","Occurrences"]])

# ═══════════════════════════════════════════════════════════
# 6. CRIME CATEGORY BREAKDOWN
# ═══════════════════════════════════════════════════════════
section(6, "CRIME CATEGORY BREAKDOWN")

cat_year  = df.groupby(["Year","Crime_Category"]).size().reset_index(name="Count")
cat_pivot = cat_year.pivot(index="Year", columns="Crime_Category", values="Count").fillna(0)
pretty(cat_pivot.astype(int).reset_index(), "Category × Year pivot")

fig, ax = plt.subplots(figsize=(10, 5))
cats = cat_pivot.columns
x    = np.arange(len(cat_pivot.index))
w    = 0.18
for i, cat in enumerate(cats):
    ax.bar(x + i*w, cat_pivot[cat], width=w, label=cat, color=PALETTE[i % len(PALETTE)])
ax.set(title="Crime Category Breakdown by Year",
       xlabel="Year", ylabel="FIRs")
ax.set_xticks(x + w * 1.5)
ax.set_xticklabels(cat_pivot.index)
ax.legend(fontsize=9, loc="upper right")
ax.grid(True, axis="y")
show(fig, "6 · Crime Category Breakdown")

# ═══════════════════════════════════════════════════════════
# 7. MONTHLY / SEASONAL ANALYSIS
# ═══════════════════════════════════════════════════════════
section(7, "MONTHLY / SEASONAL ANALYSIS")

month_order = ["January","February","March","April","May","June",
               "July","August","September","October","November","December"]
monthly = df.groupby("Month_Name").size().reindex(month_order).reset_index(name="Count")
pretty(monthly)

fig, ax = plt.subplots(figsize=(11, 4))
ax.bar(monthly["Month_Name"], monthly["Count"], color="#58a6ff", alpha=0.8)
ax.plot(monthly["Month_Name"], monthly["Count"], color="#facc15",
        linewidth=2, marker="o", markersize=5)
ax.set(title="Crimes by Month (All Years Combined)", ylabel="Total FIRs")
ax.tick_params(axis="x", rotation=30)
ax.grid(True, axis="y")
show(fig, "7 · Monthly Seasonality")

# ═══════════════════════════════════════════════════════════
# 8. TIME-OF-DAY / SHIFT ANALYSIS
# ═══════════════════════════════════════════════════════════
section(8, "TIME-OF-DAY ANALYSIS")

shift_ct = df.groupby("Shift").size().reset_index(name="Count").sort_values("Count", ascending=False)
pretty(shift_ct, "Crimes by shift")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
ax1.pie(shift_ct["Count"], labels=shift_ct["Shift"], autopct="%1.1f%%",
        colors=["#58a6ff","#f97316","#1e3a5f"], startangle=140,
        textprops={"color":"#c9d1d9","fontsize":9})
ax1.set_title("Crime Distribution by Shift")

hour_crime = df.groupby(["Hour","Crime_Category"]).size().reset_index(name="Count")
hour_pivot = hour_crime.pivot(index="Crime_Category", columns="Hour", values="Count").fillna(0)
sns.heatmap(hour_pivot, ax=ax2, cmap="YlOrRd", linewidths=0.3,
            cbar_kws={"label":"FIRs"}, fmt=".0f")
ax2.set(title="Crime Type × Hour of Day", xlabel="Hour (0–23)")
ax2.tick_params(axis="y", rotation=0)
show(fig, "8 · Shift & Hour Analysis")

# ═══════════════════════════════════════════════════════════
# 9. SOLVE RATE ANALYSIS
# ═══════════════════════════════════════════════════════════
section(9, "CASE SOLVE RATE BY CRIME TYPE")

solve = df.groupby(["Crime_Type","Case_Status"]).size().unstack(fill_value=0).reset_index()
solve["Total"]      = solve.get("Solved", pd.Series(0, index=solve.index)) + \
                      solve.get("Unsolved", pd.Series(0, index=solve.index))
solve["Solve_Rate"] = (solve.get("Solved", 0) / solve["Total"] * 100).round(1)
solve = solve.sort_values("Solve_Rate", ascending=False)
pretty(solve[["Crime_Type","Solved","Unsolved","Solve_Rate"]])

fig, ax = plt.subplots(figsize=(10, 6))
colors_sr = ["#34d399" if r >= 50 else "#fb7185" for r in solve["Solve_Rate"]]
ax.barh(solve["Crime_Type"], solve["Solve_Rate"], color=colors_sr)
ax.axvline(50, color="#facc15", linewidth=1.5, linestyle="--", label="50% threshold")
for i, r in enumerate(solve["Solve_Rate"]):
    ax.text(r + 0.5, i, f"{r:.1f}%", va="center", fontsize=8.5)
ax.set(title="Case Solve Rate by Crime Type (%)", xlabel="Solve Rate (%)", xlim=(0, 85))
ax.invert_yaxis()
ax.legend()
ax.grid(True, axis="x")
show(fig, "9 · Solve Rate by Crime Type")

# ═══════════════════════════════════════════════════════════
# 10. VICTIM DEMOGRAPHICS
# ═══════════════════════════════════════════════════════════
section(10, "VICTIM DEMOGRAPHICS")

gender = df["Victim_Gender"].value_counts()
age    = df["Victim_Age_Group"].value_counts()
pretty(gender, "Gender distribution")
pretty(age, "Age-group distribution")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
ax1.pie(gender, labels=gender.index, autopct="%1.1f%%",
        colors=["#58a6ff","#e879f9","#94a3b8"], startangle=140,
        textprops={"color":"#c9d1d9","fontsize":9})
ax1.set_title("Victim Gender Distribution")

age_ordered = age.reindex(["Minor (<18)","Young Adult (18–30)","Adult (31–50)","Senior (50+)"])
ax2.bar(age_ordered.index, age_ordered.values, color=PALETTE[:4])
ax2.set(title="Victim Age Group Distribution", ylabel="Count")
ax2.tick_params(axis="x", rotation=20)
ax2.grid(True, axis="y")
show(fig, "10 · Victim Demographics")

# ═══════════════════════════════════════════════════════════
# 11. ARREST RATE BY ZONE
# ═══════════════════════════════════════════════════════════
section(11, "ARREST RATE BY ZONE")

arrest = df.groupby(["Zone","Accused_Arrested"]).size().unstack(fill_value=0).reset_index()
arrest["Total"]       = arrest.sum(axis=1, numeric_only=True)
arrest["Arrest_Rate"] = (arrest.get("Yes", 0) / arrest["Total"] * 100).round(1)
pretty(arrest[["Zone","Yes","No","Arrest_Rate"]])

fig, ax = plt.subplots(figsize=(9, 4))
bars = ax.bar(arrest["Zone"].str.replace(" – ", "\n"), arrest["Arrest_Rate"],
              color=[ZONE_COLORS.get(z, "#58a6ff") for z in arrest["Zone"]])
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f"{bar.get_height():.1f}%", ha="center", fontsize=9)
ax.set(title="Arrest Rate (%) by Zone", ylabel="Arrest Rate (%)", ylim=(0, 65))
ax.tick_params(axis="x", labelsize=8)
ax.grid(True, axis="y")
show(fig, "11 · Arrest Rate by Zone")

# ═══════════════════════════════════════════════════════════
# 12. HEATMAP — CRIME TYPE × POLICE STATION
# ═══════════════════════════════════════════════════════════
section(12, "HEATMAP — CRIME TYPE × STATION")

hm_data  = df.groupby(["Police_Station","Crime_Type"]).size().reset_index(name="Count")
hm_pivot = hm_data.pivot(index="Police_Station", columns="Crime_Type", values="Count").fillna(0)

fig, ax = plt.subplots(figsize=(18, 10))
sns.heatmap(hm_pivot, ax=ax, cmap="magma", linewidths=0.3,
            cbar_kws={"label":"Incident Count"}, annot=False)
ax.set(title="Crime Type Distribution Across Police Stations", xlabel="", ylabel="")
ax.tick_params(axis="x", rotation=35, labelsize=8.5)
ax.tick_params(axis="y", labelsize=8.5)
show(fig, "12 · Heatmap Crime × Station")

# ═══════════════════════════════════════════════════════════
# 13. YoY % CHANGE TABLE (ALL STATIONS)
# ═══════════════════════════════════════════════════════════
section(13, "YEAR-OVER-YEAR % CHANGE PER STATION")

sy  = df.groupby(["Police_Station","Year"]).size().unstack(fill_value=0)
yoy = sy.pct_change(axis=1).mul(100).round(1)
pretty(yoy.reset_index(), "YoY % change per station")

# ═══════════════════════════════════════════════════════════
# 14. TOP 5 DANGEROUS & SAFEST STATIONS
# ═══════════════════════════════════════════════════════════
section(14, "TOP 5 DANGEROUS vs SAFEST STATIONS (Avg/Year)")

avg_yr = (df.groupby("Police_Station").size()
            .div(5).round(0).astype(int)
            .reset_index(name="Avg_Annual_Crimes"))
avg_yr = avg_yr.merge(df[["Police_Station","Zone"]].drop_duplicates(), on="Police_Station")
top5_d = avg_yr.nlargest(5, "Avg_Annual_Crimes")
top5_s = avg_yr.nsmallest(5, "Avg_Annual_Crimes")

pretty(top5_d[["Police_Station","Zone","Avg_Annual_Crimes"]], "🔴 Top 5 Most Crime-Prone Stations")
pretty(top5_s[["Police_Station","Zone","Avg_Annual_Crimes"]], "🟢 Top 5 Safest Stations")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))
ax1.barh(top5_d["Police_Station"], top5_d["Avg_Annual_Crimes"], color="#fb7185")
ax1.set(title="🔴 Top 5 High-Crime Stations", xlabel="Avg Annual FIRs")
ax1.invert_yaxis()
ax1.grid(True, axis="x")

ax2.barh(top5_s["Police_Station"], top5_s["Avg_Annual_Crimes"], color="#34d399")
ax2.set(title="🟢 Top 5 Low-Crime Stations", xlabel="Avg Annual FIRs")
ax2.invert_yaxis()
ax2.grid(True, axis="x")
show(fig, "14 · Top 5 Dangerous vs Safest")

# ═══════════════════════════════════════════════════════════
# INTERACTIVE QUERY FUNCTION
# ═══════════════════════════════════════════════════════════
section("★", "INTERACTIVE QUERY — Custom Questions")

def query(question: str):
    q = question.lower().strip()
    print(f"\n  🔎  Query: \"{question}\"")

    for station in df["Police_Station"].unique():
        if station.lower() in q:
            top = df[df["Police_Station"]==station]["Crime_Type"].value_counts().head(3)
            pretty(top, f"📍 {station} — Top 3 crimes")
            trend = df[df["Police_Station"]==station].groupby("Year").size()
            direction = "📈 Increasing" if trend.iloc[-1] > trend.iloc[0] else "📉 Decreasing"
            print(f"      Trend (2020→2024): {direction}")
            return

    if "increase" in q or "increased" in q:
        inc = change_df[change_df["Direction"]=="Increased ▲"].sort_values("Change_%", ascending=False)
        pretty(inc[["Police_Station","Zone","Change_%"]], "📈 Stations where crime INCREASED")

    elif "decrease" in q or "decreased" in q or "safe" in q:
        dec = change_df[change_df["Direction"]=="Decreased ▼"].sort_values("Change_%")
        pretty(dec[["Police_Station","Zone","Change_%"]], "📉 Stations where crime DECREASED")

    elif "highest" in q or "most dangerous" in q or "worst" in q:
        pretty(avg_yr.nlargest(5,"Avg_Annual_Crimes")[["Police_Station","Zone","Avg_Annual_Crimes"]],
               "🔴 Most crime-prone stations (Avg/Year)")

    elif "safest" in q or "lowest" in q:
        pretty(avg_yr.nsmallest(5,"Avg_Annual_Crimes")[["Police_Station","Zone","Avg_Annual_Crimes"]],
               "🟢 Safest stations (Avg/Year)")

    elif any(c.lower() in q for c in df["Crime_Type"].unique()):
        for c in df["Crime_Type"].unique():
            if c.lower() in q:
                sub = df[df["Crime_Type"]==c].groupby("Police_Station").size().nlargest(5).reset_index(name="Count")
                pretty(sub, f"🔍 Top 5 stations for '{c}'")
                break
    else:
        print("  ℹ️   Query not recognised. Try: station name, 'increase', 'decrease', 'safest', or a crime type.")

query("Which stations saw crime increase?")
query("Which stations are the safest?")
query("What is the top crime in Andheri?")
query("Top stations for Drug Trafficking")
query("Where did crime decrease the most?")

# ═══════════════════════════════════════════════════════════
# KEEP ALL WINDOWS OPEN UNTIL USER CLOSES THEM
# ═══════════════════════════════════════════════════════════
print(f"\n{DIVIDER}")
print("  ✅  ANALYSIS COMPLETE")
print("  All chart windows are open. Close them to exit.")
print(DIVIDER)

plt.show(block=True)   # ← blocks here; all windows stay alive until manually closed
