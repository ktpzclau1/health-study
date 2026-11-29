import pandas as pd


def __init__(self, df):
        """
        Kontrollerar och sparar datasetet.

        Parametrar:
            df: En Pandas DataFrame med hälsodata.

        Raises:
            TypeError: Om df inte är en DataFrame.
            ValueError: Om datasetet är tomt eller
            saknar nödvändiga kolumner.
        """

        if not isinstance(df, pd.DataFrame):
            raise TypeError(
                "Datasetet måste vara en DataFrame."
            )

        if df.empty:
            raise ValueError("Datasetet är tomt.")

        required_columns = [
            "age",
            "weight",
            "height",
            "systolic_bp",
            "cholesterol",
            "smoker",
            "disease"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            raise ValueError(
                f"Kolumner saknas: {missing_columns}"
            )

        if not df["disease"].dropna().isin([0, 1]).all():
            raise ValueError(
                "Disease måste innehålla 0 eller 1."
            )

        self.df = df.copy()
