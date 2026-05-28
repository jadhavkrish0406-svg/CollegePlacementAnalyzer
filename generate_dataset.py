import pandas as pd
import numpy as np
import random

np.random.seed(42)
random.seed(42)

colleges = [
    "IIT Bombay", "IIT Delhi", "IIT Madras", "NIT Trichy", "NIT Warangal",
    "BITS Pilani", "VIT Vellore", "Amity University", "SRM University",
    "Symbiosis Pune", "MIT Pune", "NMIMS Mumbai", "Christ University",
    "Manipal University", "LPU Jalandhar", "Chandigarh University",
    "Lovely Professional University", "DY Patil College", "KIIT Bhubaneswar",
    "Thapar University"
]

college_tier = {
    "IIT Bombay": "Tier 1", "IIT Delhi": "Tier 1", "IIT Madras": "Tier 1",
    "NIT Trichy": "Tier 1", "NIT Warangal": "Tier 1", "BITS Pilani": "Tier 1",
    "VIT Vellore": "Tier 2", "Amity University": "Tier 2", "SRM University": "Tier 2",
    "Symbiosis Pune": "Tier 2", "MIT Pune": "Tier 2", "NMIMS Mumbai": "Tier 2",
    "Christ University": "Tier 3", "Manipal University": "Tier 2",
    "LPU Jalandhar": "Tier 3", "Chandigarh University": "Tier 3",
    "Lovely Professional University": "Tier 3", "DY Patil College": "Tier 3",
    "KIIT Bhubaneswar": "Tier 2", "Thapar University": "Tier 2"
}

streams = ["Computer Science", "IT", "Electronics", "Mechanical", "Civil", "MBA", "Data Science"]

companies = [
    "TCS", "Infosys", "Wipro", "Accenture", "Cognizant",
    "Amazon", "Google", "Microsoft", "Flipkart", "Zomato",
    "HCL", "Tech Mahindra", "Capgemini", "IBM", "Deloitte",
    "HDFC Bank", "ICICI Bank", "Byju's", "Ola", "Paytm"
]

company_tier = {
    "Google": "Top", "Amazon": "Top", "Microsoft": "Top", "Flipkart": "Top",
    "Deloitte": "Good", "IBM": "Good", "HDFC Bank": "Good", "ICICI Bank": "Good",
    "Zomato": "Good", "Byju's": "Good",
    "TCS": "Mass", "Infosys": "Mass", "Wipro": "Mass", "Accenture": "Mass",
    "Cognizant": "Mass", "HCL": "Mass", "Tech Mahindra": "Mass",
    "Capgemini": "Mass", "Ola": "Mass", "Paytm": "Mass"
}

def claimed_placement(tier):
    if tier == "Tier 1":
        return random.randint(88, 100)
    elif tier == "Tier 2":
        return random.randint(80, 95)
    else:
        return random.randint(75, 95)

def actual_placement(tier):
    if tier == "Tier 1":
        return random.randint(80, 95)
    elif tier == "Tier 2":
        return random.randint(55, 78)
    else:
        return random.randint(30, 60)

def claimed_salary(tier):
    if tier == "Tier 1":
        return round(random.uniform(18, 45), 1)
    elif tier == "Tier 2":
        return round(random.uniform(8, 18), 1)
    else:
        return round(random.uniform(5, 10), 1)

def actual_salary(tier):
    if tier == "Tier 1":
        return round(random.uniform(12, 35), 1)
    elif tier == "Tier 2":
        return round(random.uniform(4, 10), 1)
    else:
        return round(random.uniform(2.5, 5), 1)

def students_placed(tier):
    if tier == "Tier 1":
        return random.randint(400, 800)
    elif tier == "Tier 2":
        return random.randint(200, 500)
    else:
        return random.randint(100, 300)

n = 1000
college_list = [random.choice(colleges) for _ in range(n)]
tiers = [college_tier[c] for c in college_list]

data = {
    "College": college_list,
    "Tier": tiers,
    "Stream": [random.choice(streams) for _ in range(n)],
    "Year": [random.choice([2020, 2021, 2022, 2023, 2024]) for _ in range(n)],
    "Company": [random.choice(companies) for _ in range(n)],
    "Claimed Placement %": [claimed_placement(t) for t in tiers],
    "Actual Placement %": [actual_placement(t) for t in tiers],
    "Claimed Avg Salary (LPA)": [claimed_salary(t) for t in tiers],
    "Actual Avg Salary (LPA)": [actual_salary(t) for t in tiers],
    "Students Placed": [students_placed(t) for t in tiers],
    "Internship Converted": [random.choice(["Yes", "No"]) for _ in range(n)],
    "City": [random.choice(["Mumbai", "Delhi", "Bangalore", "Pune", "Hyderabad", "Chennai", "Kolkata"]) for _ in range(n)]
}

data["Company Tier"] = [company_tier[c] for c in data["Company"]]
data["Placement Gap %"] = [round(data["Claimed Placement %"][i] - data["Actual Placement %"][i], 1) for i in range(n)]
data["Salary Gap (LPA)"] = [round(data["Claimed Avg Salary (LPA)"][i] - data["Actual Avg Salary (LPA)"][i], 1) for i in range(n)]

df = pd.DataFrame(data)
df.to_csv("data/placement_data.csv", index=False)
print(f"Dataset created: {len(df)} records saved to data/placement_data.csv")
