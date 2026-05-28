import pandas as pd

def clean_data():
    df = pd.read_csv("data/placement_data.csv")

    print("=== RAW DATA INFO ===")
    print(f"Shape: {df.shape}")
    print(f"Null values:\n{df.isnull().sum()}")
    print(f"Duplicates: {df.duplicated().sum()}")

    df.drop_duplicates(inplace=True)
    df.fillna("Unknown", inplace=True)

    for col in ["College", "Tier", "Stream", "Company", "City", "Internship Converted", "Company Tier"]:
        df[col] = df[col].str.strip().str.title()

    for col in ["Claimed Placement %", "Actual Placement %", "Claimed Avg Salary (LPA)",
                "Actual Avg Salary (LPA)", "Placement Gap %", "Salary Gap (LPA)"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df.dropna(inplace=True)

    df.to_csv("data/cleaned_placement_data.csv", index=False)
    print(f"\n=== CLEANED DATA ===")
    print(f"Shape after cleaning: {df.shape}")
    print("Saved to data/cleaned_placement_data.csv")
    return df

if __name__ == "__main__":
    clean_data()
