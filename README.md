# College Placement Reality Check

> An data analytics project that exposes the gap between what Indian colleges claim about placements vs what actually happens — analyzing placement %, salary, company quality, and stream-wise trends.

---

## Objective

Indian colleges advertise 90-100% placements and high salary packages. But is that the reality?
This project analyzes:
- Claimed vs Actual Placement %
- Claimed vs Actual Average Salary
- Which colleges are most misleading?
- Which streams get the best placements?
- What kind of companies actually come for placements?
- Year-wise placement trends

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core programming |
| Pandas | Data cleaning & analysis |
| Matplotlib | Charts & visualizations |
| Seaborn | Advanced visualizations |
| OpenPyXL | Excel report generation |

---

## Project Structure

```
CollegePlacementAnalyzer/
│
├── data/
│   ├── placement_data.csv            # Raw dataset (1000 records)
│   └── cleaned_placement_data.csv    # Cleaned dataset
│
├── outputs/
│   ├── 1_claimed_vs_actual_placement.png
│   ├── 2_claimed_vs_actual_salary.png
│   ├── 3_most_misleading_colleges.png
│   ├── 4_best_streams.png
│   ├── 5_company_tier_distribution.png
│   ├── 6_yearwise_trend.png
│   ├── 7_salary_gap_heatmap.png
│   ├── 8_internship_conversion.png
│   ├── 9_city_salary.png
│   ├── 10_dashboard.png
│   └── placement_analysis.xlsx
│
├── generate_dataset.py
├── data_cleaning.py
├── analysis.py
├── visualizations.py
├── main.py
├── requirements.txt
└── README.md
```

---

## How to Run

```bash
git clone https://github.com/jadhavkrish0406-svg/CollegePlacementAnalyzer.git
cd CollegePlacementAnalyzer
python main.py
```

---

## Key Findings

- Tier 3 colleges overstate placement % by up to 35-40%
- Claimed salary is often 2x-3x higher than actual salary
- 60%+ placements are in Mass Hiring companies (TCS, Infosys, Wipro)
- Computer Science & Data Science streams have highest actual placement %
- Bangalore & Hyderabad offer highest actual salaries

---

## Sample Dashboard

![Dashboard](outputs/10_dashboard.png)

---

## Author

**Krish**
- BSc IT | CGPA: 8.90
- Data Analytics & Data Science Certified
- [LinkedIn](https://linkedin.com/in/YOUR_PROFILE) | [GitHub](https://github.com/jadhavkrish0406-svg)
