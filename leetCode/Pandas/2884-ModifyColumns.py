# 2884. Modify Columns (Easy)
# https://leetcode.com/problems/modify-columns/
# Double every value in the salary column of the employees DataFrame.

import pandas as pd

def modifySalaryColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees['salary'] = employees['salary'] * 2
    return employees
