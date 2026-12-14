# 2879. Display the First Three Rows (Easy)
# https://leetcode.com/problems/display-the-first-three-rows/
# Return the first 3 rows of the employees DataFrame.

import pandas as pd

def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees.head(3)
