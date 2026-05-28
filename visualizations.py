import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings("ignore")

sns.set_theme(style="whitegrid")
COLORS = sns.color_palette("Set2", 10)

df = pd.read_csv("data/cleaned_placement_data.csv")

# 1. Claimed vs Actual Placement % by Tier
fig, ax = plt.subplots(figsize=(10, 5))
tier_data = df.groupby("Tier")[["Claimed Placement %", "Actual Placement %"]].mean().round(2)
tier_data.plot(kind="bar", ax=ax, color=["#e74c3c", "#2ecc71"], edgecolor="white")
ax.set_title("Claimed vs Actual Placement % by College Tier", fontsize=14, fontweight="bold")
ax.set_xlabel("College Tier"); ax.set_ylabel("Placement %")
ax.legend(["Claimed %", "Actual %"])
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/1_claimed_vs_actual_placement.png", dpi=150)
plt.close()
print("[OK] Chart 1 saved: Claimed vs Actual Placement")

# 2. Claimed vs Actual Salary by Tier
fig, ax = plt.subplots(figsize=(10, 5))
salary_data = df.groupby("Tier")[["Claimed Avg Salary (LPA)", "Actual Avg Salary (LPA)"]].mean().round(2)
salary_data.plot(kind="bar", ax=ax, color=["#e74c3c", "#2ecc71"], edgecolor="white")
ax.set_title("Claimed vs Actual Average Salary by College Tier (LPA)", fontsize=14, fontweight="bold")
ax.set_xlabel("College Tier"); ax.set_ylabel("Salary (LPA)")
ax.legend(["Claimed Salary", "Actual Salary"])
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("outputs/2_claimed_vs_actual_salary.png", dpi=150)
plt.close()
print("[OK] Chart 2 saved: Claimed vs Actual Salary")

# 3. Top 10 Most Misleading Colleges
fig, ax = plt.subplots(figsize=(12, 6))
gap_data = df.groupby("College")["Placement Gap %"].mean().round(2).sort_values(ascending=False).head(10)
bars = ax.barh(gap_data.index, gap_data.values, color=sns.color_palette("Reds_r", 10))
ax.bar_label(bars, fmt="%.1f%%", padding=3, fontsize=9)
ax.set_title("Top 10 Colleges with Highest Placement Gap\n(Claimed % - Actual %)", fontsize=14, fontweight="bold")
ax.set_xlabel("Placement Gap %")
ax.invert_yaxis()
plt.tight_layout()
plt.savefig("outputs/3_most_misleading_colleges.png", dpi=150)
plt.close()
print("[OK] Chart 3 saved: Most Misleading Colleges")

# 4. Best Streams for Placement
fig, ax = plt.subplots(figsize=(10, 5))
stream_data = df.groupby("Stream")["Actual Placement %"].mean().round(2).sort_values(ascending=False)
bars = ax.bar(stream_data.index, stream_data.values, color=sns.color_palette("Blues_d", len(stream_data)))
ax.bar_label(bars, fmt="%.1f%%", padding=3, fontsize=9)
ax.set_title("Actual Placement % by Stream", fontsize=14, fontweight="bold")
ax.set_xlabel("Stream"); ax.set_ylabel("Actual Placement %")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("outputs/4_best_streams.png", dpi=150)
plt.close()
print("[OK] Chart 4 saved: Best Streams")

# 5. Company Tier Distribution Pie
fig, ax = plt.subplots(figsize=(7, 7))
company_tier = df["Company Tier"].value_counts()
ax.pie(company_tier.values, labels=company_tier.index, autopct="%1.1f%%",
       colors=sns.color_palette("Set2", len(company_tier)), startangle=140,
       wedgeprops={"edgecolor": "white", "linewidth": 1.5})
ax.set_title("Company Tier Distribution in Placements", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/5_company_tier_distribution.png", dpi=150)
plt.close()
print("[OK] Chart 5 saved: Company Tier Distribution")

# 6. Year wise Placement Trend
fig, ax = plt.subplots(figsize=(10, 5))
year_data = df.groupby("Year")["Actual Placement %"].mean().round(2)
ax.plot(year_data.index, year_data.values, marker="o", color="#3498db", linewidth=2.5, markersize=8)
ax.fill_between(year_data.index, year_data.values, alpha=0.2, color="#3498db")
for x, y in zip(year_data.index, year_data.values):
    ax.annotate(f"{y}%", (x, y), textcoords="offset points", xytext=(0, 10), ha="center", fontsize=9)
ax.set_title("Year-wise Actual Placement % Trend", fontsize=14, fontweight="bold")
ax.set_xlabel("Year"); ax.set_ylabel("Actual Placement %")
plt.tight_layout()
plt.savefig("outputs/6_yearwise_trend.png", dpi=150)
plt.close()
print("[OK] Chart 6 saved: Year-wise Trend")

# 7. Salary Gap Heatmap by Tier and Stream
fig, ax = plt.subplots(figsize=(12, 6))
pivot = df.pivot_table(values="Salary Gap (LPA)", index="Stream", columns="Tier", aggfunc="mean").round(1)
sns.heatmap(pivot, annot=True, fmt=".1f", cmap="Reds", linewidths=0.5,
            cbar_kws={"label": "Salary Gap (LPA)"}, ax=ax)
ax.set_title("Salary Gap Heatmap: Stream x College Tier\n(Claimed - Actual Salary)", fontsize=14, fontweight="bold")
plt.tight_layout()
plt.savefig("outputs/7_salary_gap_heatmap.png", dpi=150)
plt.close()
print("[OK] Chart 7 saved: Salary Gap Heatmap")

# 8. Internship Conversion Rate
fig, ax = plt.subplots(figsize=(7, 5))
intern_data = df["Internship Converted"].value_counts()
bars = ax.bar(intern_data.index, intern_data.values, color=["#2ecc71", "#e74c3c"])
ax.bar_label(bars, padding=3, fontsize=10)
ax.set_title("Internship to Full-time Job Conversion", fontsize=14, fontweight="bold")
ax.set_xlabel("Converted to Job"); ax.set_ylabel("Count")
plt.tight_layout()
plt.savefig("outputs/8_internship_conversion.png", dpi=150)
plt.close()
print("[OK] Chart 8 saved: Internship Conversion")

# 9. City wise Average Salary
fig, ax = plt.subplots(figsize=(10, 5))
city_data = df.groupby("City")["Actual Avg Salary (LPA)"].mean().round(2).sort_values(ascending=False)
bars = ax.bar(city_data.index, city_data.values, color=sns.color_palette("OrRd", len(city_data)))
ax.bar_label(bars, fmt="%.1f", padding=3, fontsize=9)
ax.set_title("Average Actual Salary by City (LPA)", fontsize=14, fontweight="bold")
ax.set_xlabel("City"); ax.set_ylabel("Avg Salary (LPA)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("outputs/9_city_salary.png", dpi=150)
plt.close()
print("[OK] Chart 9 saved: City Salary")

# 10. Full Dashboard
fig, axes = plt.subplots(2, 3, figsize=(18, 10))
fig.suptitle("College Placement Reality Check - Dashboard", fontsize=18, fontweight="bold", y=1.01)

# (0,0) Claimed vs Actual Placement
tier_data = df.groupby("Tier")[["Claimed Placement %", "Actual Placement %"]].mean().round(2)
tier_data.plot(kind="bar", ax=axes[0, 0], color=["#e74c3c", "#2ecc71"], edgecolor="white")
axes[0, 0].set_title("Claimed vs Actual Placement %")
axes[0, 0].tick_params(axis="x", rotation=0)
axes[0, 0].legend(["Claimed", "Actual"], fontsize=8)

# (0,1) Claimed vs Actual Salary
salary_data = df.groupby("Tier")[["Claimed Avg Salary (LPA)", "Actual Avg Salary (LPA)"]].mean().round(2)
salary_data.plot(kind="bar", ax=axes[0, 1], color=["#e74c3c", "#2ecc71"], edgecolor="white")
axes[0, 1].set_title("Claimed vs Actual Salary (LPA)")
axes[0, 1].tick_params(axis="x", rotation=0)
axes[0, 1].legend(["Claimed", "Actual"], fontsize=8)

# (0,2) Company Tier Pie
company_tier = df["Company Tier"].value_counts()
axes[0, 2].pie(company_tier.values, labels=company_tier.index, autopct="%1.1f%%",
               colors=sns.color_palette("Set2", len(company_tier)))
axes[0, 2].set_title("Company Tier Distribution")

# (1,0) Best Streams
stream_data = df.groupby("Stream")["Actual Placement %"].mean().round(2).sort_values(ascending=False)
axes[1, 0].bar(stream_data.index, stream_data.values, color=sns.color_palette("Blues_d", len(stream_data)))
axes[1, 0].set_title("Placement % by Stream")
axes[1, 0].tick_params(axis="x", rotation=45)

# (1,1) Year Trend
year_data = df.groupby("Year")["Actual Placement %"].mean().round(2)
axes[1, 1].plot(year_data.index, year_data.values, marker="o", color="#3498db", linewidth=2.5)
axes[1, 1].set_title("Year-wise Placement Trend")

# (1,2) City Salary
city_data = df.groupby("City")["Actual Avg Salary (LPA)"].mean().round(2).sort_values(ascending=False)
axes[1, 2].bar(city_data.index, city_data.values, color=sns.color_palette("OrRd", len(city_data)))
axes[1, 2].set_title("Avg Salary by City")
axes[1, 2].tick_params(axis="x", rotation=45)

plt.tight_layout()
plt.savefig("outputs/10_dashboard.png", dpi=150, bbox_inches="tight")
plt.close()
print("[OK] Chart 10 saved: Full Dashboard")

print("\n[DONE] All charts saved in outputs/ folder!")
