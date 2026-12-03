import pandas as pd


def inspect_dataset(df: pd.DataFrame) -> dict:

    rows, columns = df.shape
    column_info = {}

    for column in df.columns:
        column_info[column] = {
            "dtype": str(df[column].dtype),
            "missing_values": int(df[column].isna().sum()),
            "missing_percentage": round(
                df[column].isna().mean() * 100, 2
            ),
            "unique_values": int(df[column].nunique())
        }

    duplicates = int(df.duplicated().sum())

    statistics = df.describe(
        include="all"
    ).fillna("").to_dict()

    return {
        "dimensions": {
            "rows": rows,
            "columns": columns
        },
        "columns": column_info,
        "duplicates": duplicates,
        "statistics": statistics,
        "memory_usage_bytes": int(
            df.memory_usage(deep=True).sum()
        )
    }