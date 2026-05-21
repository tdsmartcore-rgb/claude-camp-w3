
import pandas as pd
import json

# ──────────────────────────────────────────
# Function 1：read CSV file and return DataFrame
# ──────────────────────────────────────────

def load_data(filepath: str) -> pd.DataFrame:
    """
    read CSV file and return DataFrame.
    filepath: CSV file path
    """
    df = pd.read_csv(filepath, encoding="utf-8-sig")

    # check if required columns exist
    required_columns = {"Name", "Email", "Join Date", "Country", "Completion Status"}
    missing = required_columns - set(df.columns)
    if missing:
        raise ValueError(f"CSV file is missing the following columns: {missing}")

    return df


# ──────────────────────────────────────────
# Function 2：analyze data
# ──────────────────────────────────────────

def analyze_data(df: pd.DataFrame) -> dict:
    """
    analyze DataFrame and return a dictionary with the results.

    Analysis content:
    - total_students: total number of students
    - country_counts: counts of students by country (dictionary)
    - completion_rate: completion rate (0.0 ~ 1.0)
    - completed_count: number of completed students
    - not_completed_count: number of not completed students
    """

    # 📌 count total students
    
    total = len(df)

    # 📌 count students by country
    
    country_counts = df["Country"].value_counts().to_dict()

    # 📌 count completion rate
    completion_rate = (df["Completion Status"] == "Completed").mean()

    # 📌 count completed and not completed students
    completed = int((df["Completion Status"] == "Completed").sum())
    not_completed = int((df["Completion Status"] == "Not Completed").sum())

    return {
        "total_students": total,
        "country_counts": country_counts,
        "completion_rate": round(float(completion_rate), 4), 
        "completed_count": completed,
        "not_completed_count": not_completed,
    }


# ──────────────────────────────────────────
# Function 3：save report as JSON
# ──────────────────────────────────────────

def save_report(report: dict, output_path: str = "report.json") -> None:
    """
    Save the analysis results dictionary as a JSON file.
    ensure_ascii=False: allow non-ASCII characters to be written directly instead of being converted to \\uXXXX format
    indent=4: format the JSON with indentation for better readability
    """
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=4)
    print(f"✅ Report saved to: {output_path}")


# ──────────────────────────────────────────
# Function 4：main function, tie all steps together
# ──────────────────────────────────────────
def main():
    print("📂 Loading data...")
    df = load_data("students.csv")
    print(f"   Total records loaded: {len(df)}\n")

    print("🔍 Analyzing data...")
    report = analyze_data(df)

    print("📊 Analysis Results:")
    print(f"   Total Students: {report['total_students']}")
    print(f"   Students by Country: {report['country_counts']}")
    print(f"   Completion Rate: {report['completion_rate'] * 100:.2f}%")
    print(f"   Completed: {report['completed_count']} students")
    print(f"   Not Completed: {report['not_completed_count']} students\n")

    save_report(report)


if __name__ == "__main__":
    main()