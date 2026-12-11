
# Week 1 Assessment - Python & Data Engineering

## Setup Instructions
1. Clone the repository and navigate into the project directory: `cd week1-assessment`
2. Create and activate a virtual environment: `python -m venv .venv && source .venv/Scripts/activate`
3. Install required dependencies: `pip install -r requirements.txt`
4. Add `API_KEY=your_key` to a local `.env` file (excluded from Git via `.gitignore`).
5. Run scripts in order: `python src/task1_core_oop.py`, `python src/task2_files_api.py`, and `python src/task3_analysis.py`.

## Summary of Findings (5-Line Summary)
1. **Workforce & High Earners:** Out of 8 employees across 4 active departments, 5 earn above INR 50,000, with Chennai hosting half of the total staff (4 employees).
2. **Department Compensation:** Finance has the highest average salary (INR 90,000), while IT has the largest team (3 employees) averaging INR 67,667 and Sales averages INR 41,000.
3. **Department Coverage Gap:** An outer merge with `departments.csv` revealed that the **Marketing** department (budget INR 400,000) currently has zero assigned employees.
4. **Data Cleaning Integrity:** Imputing missing salaries with the dataset median (INR 56,000) and dropping duplicate records preserved central salary distribution without distortion.
5. **Assessment Scoring Trend:** Adding 5 grace marks via NumPy broadcasting and applying weighted scoring (`np.dot`) placed Student 3 highest at 96.3 and Student 2 lowest at 73.6.

# Week 1 Assement (Main Branch)

