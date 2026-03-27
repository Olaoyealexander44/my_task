import pandas as pd
import numpy as np

# Dataset
data = {
    "employee_id":  [101, 102, 103, 104, 105, 106, 107, 108],
    "department":   ["Engineering", "Marketing", "Engineering",
                     "HR", "Marketing", "Engineering", "HR", "Marketing"],
    "salary":       [85000, 52000, 91000, 47000, 61000, np.nan, 43000, 58000],
    "years_exp":    [5, 3, 8, 2, 4, 6, 1, 3],
    "performance":  ["High", "Medium", "High", "Low",
                     "Medium", "High", "Low", "Medium"],
}

df = pd.DataFrame(data)

# -------------------------
# ✅ Task C1
# -------------------------

# Get mean salary of Engineering department (ignore NaN automatically)
eng_mean_salary = df[df["department"] == "Engineering"]["salary"].mean()

# Fill missing salary ONLY where it's NaN
C1_df = df.copy()
C1_df["salary"] = C1_df["salary"].fillna(eng_mean_salary)

print("C1 — Missing salary filled:\n", C1_df[["employee_id", "department", "salary"]])


# -------------------------
# ✅ Task C2
# -------------------------

# Function to assign salary band
def get_salary_band(salary):
    if salary < 50000:
        return "Junior"
    elif salary < 80000:
        return "Mid"
    else:
        return "Senior"

# Apply to new column
C2_df = C1_df.copy()
C2_df["salary_band"] = C2_df["salary"].apply(get_salary_band)

print("\nC2 — With salary band:\n",
      C2_df[["employee_id", "salary", "salary_band"]])