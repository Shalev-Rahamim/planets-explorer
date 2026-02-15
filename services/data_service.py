import pandas as pd
import seaborn as sns


# Data Service Class
class DataService:

    def __init__(self):
        self.df = sns.load_dataset("planets")

    def _get_df(self):
        return self.df.copy()

    # Get Unique Values
    def _get_unique_values(self, col_name):
        if col_name in self.df.columns:
            return self.df[col_name].dropna().unique().tolist()
        return []

    # Main Filter Logic
    def _filter_data(
        self,
        cols=None,
        filter_col=None,
        op=None,
        value=None,
        limit=20,
        sort_by=None,
        order="desc",
    ):
        df_copy = self.df.copy()

        # 1. Apply Filters
        if filter_col and op and value and filter_col in df_copy.columns:

            is_numeric_col = pd.api.types.is_numeric_dtype(df_copy[filter_col])

            # Numeric Column Logic
            if is_numeric_col:
                if op == "contains":
                    df_copy = df_copy[
                        df_copy[filter_col]
                        .astype(str)
                        .str.contains(str(value), case=False, na=False)
                    ]
                elif op in ["==", ">", "<", ">=", "<="]:
                    try:
                        value_float = float(value)
                    except ValueError:
                        raise ValueError(
                            f"Value '{value}' is invalid for '{filter_col}'"
                        )

                    if op == "==":
                        df_copy = df_copy[df_copy[filter_col] == value_float]
                    elif op == ">":
                        df_copy = df_copy[df_copy[filter_col] > value_float]
                    elif op == "<":
                        df_copy = df_copy[df_copy[filter_col] < value_float]

            # Text Column Logic
            else:
                if op == "==":
                    df_copy = df_copy[df_copy[filter_col] == value]
                elif op == "contains":
                    df_copy = df_copy[
                        df_copy[filter_col]
                        .astype(str)
                        .str.contains(str(value), case=False, na=False)
                    ]

        # 2. Sort Data
        if sort_by and (sort_by in df_copy.columns):
            is_ascending = True if order == "asc" else False
            df_copy = df_copy.sort_values(by=sort_by, ascending=is_ascending)

        # 3. Select Columns
        if cols:
            cols_list = [c.strip() for c in cols.split(",")]
            valid_cols = [c for c in cols_list if c in self.df.columns]
            if valid_cols:
                df_copy = df_copy[valid_cols]

        # 4. Apply Limit
        try:
            limit = int(limit)
        except (ValueError, TypeError):
            limit = 20

        return df_copy.head(limit)
        
