import pandas as pd
import math


def describe(df: pd.DataFrame):
    df = df.select_dtypes(include=['float64'])
    row_index = ["count", "mean", "std", "min", "Q1", "Q2", "Q3", "max"]
    operation = [count, mean, std, min, Q1, Q2, Q3, max]
    new_df = pd.DataFrame(columns=df.columns, index=row_index)
    for col in df.columns:
        for x in range(len(row_index)):
            new_df.loc[row_index[x], col] = operation[x](df[col])
    print(new_df)


def count(col: pd.DataFrame) -> float:
    return len(col)


def mean(col: pd.DataFrame) -> float:
    return (sum(col) / len(col))


def std(col: pd.DataFrame) -> float:
    return math.sqrt(sum((col - mean(col)) ** 2) / (len(col) - 1))


def min(col: pd.DataFrame) -> float:
    if col.empty:
        return None
    start = col[0]
    for x in col:
        if start > x:
            start = x
    return start


def max(col: pd.DataFrame) -> float:
    if col.empty:
        return None
    start = col[0]
    for x in col:
        if start < x:
            start = x
    return start


def Q1(col: pd.DataFrame) -> float:
    col = col.sort_values().reset_index(drop=True)
    return (col[round(len(col) / 4)] + col[round((len(col) / 4)) - 1]) / 2


def Q2(col: pd.DataFrame) -> float:
    col = col.sort_values().reset_index(drop=True)
    return (col[round(len(col) / 2)])


def Q3(col: pd.DataFrame) -> float:
    col = col.sort_values().reset_index(drop=True)
    return (col[round((len(col) / 4) * 3)] +
            col[round(((len(col) / 4) * 3) - 1)] / 2)
