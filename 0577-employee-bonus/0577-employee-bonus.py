import pandas as pd

def employee_bonus(employee: pd.DataFrame, bonus: pd.DataFrame) -> pd.DataFrame:

    df = pd.merge(employee, bonus, on='empId', how='left')

    return df[
        (df['bonus'] < 1000) | (df['bonus'].isna())
    ][['name', 'bonus']]

# SELECT e.name, b.bonus FROM Employee e
# LEFT JOIN Bonus b on e.empId = b.empId
# WHERE b.bonus < 1000 OR b.bonus IS NULL;