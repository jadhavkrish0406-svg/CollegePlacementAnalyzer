import pandas as pd

def run_analysis():
    df = pd.read_csv("data/cleaned_placement_data.csv")

    print("=" * 55)
    print("   COLLEGE PLACEMENT REALITY CHECK - KEY INSIGHTS")
    print("=" * 55)

    print("\n[1] CLAIMED vs ACTUAL PLACEMENT % BY TIER:")
    tier_analysis = df.groupby("Tier")[["Claimed Placement %", "Actual Placement %", "Placement Gap %"]].mean().round(2)
    print(tier_analysis.to_string())

    print("\n[2] CLAIMED vs ACTUAL SALARY BY TIER (LPA):")
    salary_analysis = df.groupby("Tier")[["Claimed Avg Salary (LPA)", "Actual Avg Salary (LPA)", "Salary Gap (LPA)"]].mean().round(2)
    print(salary_analysis.to_string())

    print("\n[3] TOP 10 COLLEGES WITH HIGHEST PLACEMENT GAP (MOST MISLEADING):")
    gap_college = df.groupby("College")["Placement Gap %"].mean().round(2).sort_values(ascending=False).head(10)
    print(gap_college.to_string())

    print("\n[4] BEST STREAMS FOR PLACEMENT:")
    stream_analysis = df.groupby("Stream")[["Actual Placement %", "Actual Avg Salary (LPA)"]].mean().round(2).sort_values("Actual Placement %", ascending=False)
    print(stream_analysis.to_string())

    print("\n[5] COMPANY TIER DISTRIBUTION IN PLACEMENTS:")
    company_tier = df["Company Tier"].value_counts()
    print(company_tier.to_string())

    print("\n[6] INTERNSHIP TO JOB CONVERSION RATE:")
    internship = df["Internship Converted"].value_counts()
    print(internship.to_string())

    print("\n[7] YEAR WISE PLACEMENT TREND:")
    year_trend = df.groupby("Year")[["Actual Placement %", "Actual Avg Salary (LPA)"]].mean().round(2)
    print(year_trend.to_string())

    print("\n[8] CITY WISE AVERAGE SALARY:")
    city_salary = df.groupby("City")["Actual Avg Salary (LPA)"].mean().round(2).sort_values(ascending=False)
    print(city_salary.to_string())

    with pd.ExcelWriter("outputs/placement_analysis.xlsx", engine="openpyxl") as writer:
        tier_analysis.to_excel(writer, sheet_name="Tier Analysis")
        salary_analysis.to_excel(writer, sheet_name="Salary Analysis")
        gap_college.to_frame("Placement Gap %").to_excel(writer, sheet_name="Most Misleading Colleges")
        stream_analysis.to_excel(writer, sheet_name="Stream Analysis")
        company_tier.to_frame("Count").to_excel(writer, sheet_name="Company Tier")
        internship.to_frame("Count").to_excel(writer, sheet_name="Internship Conversion")
        year_trend.to_excel(writer, sheet_name="Year Trend")
        city_salary.to_frame("Avg Salary").to_excel(writer, sheet_name="City Salary")

    print("\n[OK] Full analysis saved to outputs/placement_analysis.xlsx")
    return df

if __name__ == "__main__":
    run_analysis()
