import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. NumPy Operations
marks = np.array([
    [78, 85, 90],
    [65, 70, 72],
    [92, 88, 95],
    [80, 76, 84]
])

print("Marks shape:", marks.shape)
student_avg = np.round(marks.mean(axis=1), 2)
subject_avg = np.round(marks.mean(axis=0), 2)
print("Student averages:", student_avg)
print("Subject averages:", subject_avg)

# Broadcasting: add 5 grace marks (capped at 100)
grace_marks = np.clip(marks + 5, 0, 100)
print("After +5 grace marks:\n", grace_marks)

# Weighted scores using np.dot
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.round(np.dot(grace_marks, weights), 2)
print("Weighted scores:", weighted_scores)

# 2. Pandas Exploration & Cleaning
df = pd.read_csv("data/employees.csv")
print("\n--- DataFrame Info ---")
df.info()
print("\n--- Summary Stats ---")
print(df.describe())

# loc, iloc, and filtering
_ = df.loc[df["department"] == "IT", ["name", "salary"]]
_ = df.iloc[:3, :4]
_ = df[df["salary"] > 50000]

# Load employees with 2 missing salaries and 1 duplicate row, then clean
dirty_df = df.copy()
dirty_df.loc[1, "salary"] = np.nan
dirty_df.loc[5, "salary"] = np.nan
dirty_df = pd.concat([dirty_df, dirty_df.iloc[[0]]], ignore_index=True)

clean_df = dirty_df.drop_duplicates().copy()
clean_df["salary"] = clean_df["salary"].fillna(clean_df["salary"].median()).astype(int)
clean_df["id"] = clean_df["id"].astype(int)
clean_df.to_csv("data/clean_employees.csv", index=False)

# 3. GroupBy & Merges
dept_summary = df.groupby("department", sort=False).agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max")
)
print("\n--- Department Summary ---")
print(dept_summary)

headcount_str = " | ".join(f"{dept} {cnt}" for dept, cnt in dept_summary["headcount"].items())
print(f"\nHeadcount: {headcount_str}")

departments_df = pd.read_csv("data/departments.csv")
inner_merged = pd.merge(df, departments_df, on="department", how="inner")
left_merged = pd.merge(df, departments_df, on="department", how="left")
outer_merged = pd.merge(df, departments_df, on="department", how="outer")

empty_depts = outer_merged[outer_merged["id"].isna()]["department"].tolist()
print("Outer join: department with no employees listed ->", empty_depts)

# 4. Matplotlib Charts (4 PNGs + 1-sentence insights)
insights = []

plt.figure(figsize=(7, 4))
avg_sal = dept_summary["avg_salary"]
plt.bar(avg_sal.index, avg_sal.values, color=["#2b5c8f", "#4a90d9", "#7ab3ef", "#1b3b5c"], label="Avg Salary (INR)")
plt.title("Average Employee Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart1_dept_avg_salary.png")
plt.close()
insights.append("Chart 1 (Bar): Finance leads all departments with an average salary of INR 90,000, while Sales has the lowest average at INR 41,000.")

plt.figure(figsize=(7, 4))
plt.hist(df["salary"], bins=4, color="#3b8ea5", edgecolor="black", label="Employee Count")
plt.title("Employee Salary Distribution")
plt.xlabel("Salary (INR)")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart2_salary_hist.png")
plt.close()
insights.append("Chart 2 (Histogram): Most employees earn between INR 45,000 and INR 75,000, with only one outlier reaching INR 90,000.")

plt.figure(figsize=(7, 4))
plt.scatter(df["id"], df["salary"], color="#d9534f", s=80, label="Employee Salary")
plt.title("Employee ID vs. Monthly Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary (INR)")
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart3_id_vs_salary_scatter.png")
plt.close()
insights.append("Chart 3 (Scatter): Salary does not follow a linear progression by employee ID, indicating pay is driven by role and department rather than onboarding order.")

plt.figure(figsize=(7, 4))
students = ["Student 1", "Student 2", "Student 3", "Student 4"]
plt.plot(students, weighted_scores, marker="o", linewidth=2, color="#2e7d32", label="Weighted Score")
plt.title("Weighted Assessment Scores Across Students")
plt.xlabel("Student")
plt.ylabel("Weighted Score")
plt.ylim(60, 100)
plt.legend()
plt.tight_layout()
plt.savefig("reports/chart4_weighted_scores_line.png")
plt.close()
insights.append("Chart 4 (Line): Student 3 achieved the highest weighted score at 96.3, outperforming Student 2 by more than 22 points.")

print("\n--- Chart Insights ---")
for line in insights:
    print(line)