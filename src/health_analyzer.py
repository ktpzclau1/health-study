import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from .analysis_utils import (
    calculate_statistics,
    calculate_disease_rate
)


class HealthAnalyzer:
    """
    En klass som används för att analysera hälsodata.

    Klassen kan beräkna statistik, undersöka
    sjukdomsandelen och skapa visualiseringar.

    Parametrar:
        df: En Pandas DataFrame med hälsodata.
    """

    def get_statistics(self):
        """
        Beräknar beskrivande statistik.

        Returnerar:
            DataFrame med medelvärde, median,
            minsta och högsta värde.
        """
        return calculate_statistics(self.df)

    def get_disease_rate(self):
        """
        Beräknar andelen deltagare med sjukdom.

        Returnerar:
            Ett tal mellan 0 och 1.
        """
        return calculate_disease_rate(self.df)

    def get_smoking_statistics(self):
        """
        Jämför systoliskt blodtryck mellan
        rökare och icke-rökare.

        Returnerar:
            DataFrame med antal deltagare,
            medelvärde och standardavvikelse.
        """
        result = self.df.groupby("smoker")[
            "systolic_bp"
        ].agg(["count", "mean", "std"])

        return result.round(2)

    def plot_blood_pressure(self):
        """
        Skapar ett histogram över blodtrycket.

        Returnerar:
            En Matplotlib-figur.
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        sns.histplot(
            data=self.df,
            x="systolic_bp",
            bins=20,
            color="steelblue",
            edgecolor="white",
            ax=ax
        )

        ax.set_title(
            "Fördelning av systoliskt blodtryck"
        )
        ax.set_xlabel("Blodtryck (mmHg)")
        ax.set_ylabel("Antal deltagare")

        fig.tight_layout()
        return fig

    def plot_smoking_comparison(self):
        """
        Skapar en boxplot som jämför blodtryck
        hos rökare och icke-rökare.

        Returnerar:
            En Matplotlib-figur.
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        sns.boxplot(
            data=self.df,
            x="smoker",
            y="systolic_bp",
            order=["No", "Yes"],
            color="lightblue",
            ax=ax
        )

        ax.set_title(
            "Blodtryck hos rökare och icke-rökare"
        )
        ax.set_xlabel("Rökvanor")
        ax.set_ylabel("Blodtryck (mmHg)")
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["Icke-rökare", "Rökare"])

        fig.tight_layout()
        return fig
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
            "disease",
            "sex"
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

    def get_correlation_matrix(self):
        """
        Beräknar Pearsons korrelation mellan
        numeriska hälsovariabler.

        Returnerar:
            En DataFrame med korrelationskoefficienter.
        """

        columns = [
            "age",
            "weight",
            "height",
            "systolic_bp",
            "cholesterol"
        ]

        return self.df[columns].corr(
            method="pearson"
        )

    def get_disease_statistics(self):
        """
        Jämför systoliskt blodtryck hos personer
        med och utan sjukdom.

        Returnerar:
            En DataFrame med antal giltiga värden,
            medelvärde, median och standardavvikelse.
        """

        result = self.df.groupby("disease")[
            "systolic_bp"
        ].agg([
            "count",
            "mean",
            "median",
            "std"
        ])

        return result.round(2)

    def get_age_group_statistics(self, interval=10):
        """
        Beräknar sjukdomsandelen per åldersgrupp.

        Parametrar:
            interval: Åldersgruppernas storlek i år.
            Standardvärdet är 10 år.

        Returnerar:
            En DataFrame med antal deltagare
            och sjukdomsandel i procent.
        """

        if not isinstance(interval, int) or interval <= 0:
            raise ValueError(
                "Intervallet måste vara ett positivt heltal."
            )

        data = self.df[
            ["age", "disease"]
        ].dropna().copy()

        if data.empty:
            raise ValueError(
                "Det finns inga giltiga observationer."
            )

        min_age = int(
            np.floor(data["age"].min() / interval)
            * interval
        )

        max_age = int(
            np.floor(data["age"].max() / interval)
            * interval + interval
        )

        bins = np.arange(
            min_age,
            max_age + 1,
            interval
        )

        data["age_group"] = pd.cut(
            data["age"],
            bins=bins,
            right=False
        )

        result = data.groupby(
            "age_group",
            observed=True
        )["disease"].agg(
            antal="count",
            antal_sjuka="sum",
            sjukdomsandel="mean"
        ).reset_index()

        result["sjukdomsandel_procent"] = (
            result["sjukdomsandel"] * 100
        )

        result["age_group"] = (
            result["age_group"].astype(str)
        )

        return result.round(2)

    def plot_correlation_heatmap(self):
        """
        Visualiserar korrelationsmatrisen.

        Returnerar:
            En Matplotlib-figur med en heatmap.
        """

        correlation = self.get_correlation_matrix()

        fig, ax = plt.subplots(figsize=(10, 7))

        sns.heatmap(
            correlation,
            annot=True,
            fmt=".2f",
            cmap="coolwarm",
            center=0,
            vmin=-1,
            vmax=1,
            linewidths=0.5,
            ax=ax
        )

        ax.set_title(
            "Korrelationsmatris för hälsodata",
            fontsize=15
        )

        fig.tight_layout()

        return fig
    
    def plot_age_blood_pressure(self):
        """
        Visualiserar sambandet mellan ålder
        och systoliskt blodtryck.

        Returnerar:
            En Matplotlib-figur med scatterplot
            och regressionslinje.
        """

        fig, ax = plt.subplots(figsize=(10, 6))

        sns.regplot(
            data=self.df,
            x="age",
            y="systolic_bp",
            scatter_kws={
                "alpha": 0.4,
                "color": "#89C5B5"
            },
            line_kws={
                "color": "#D45B82",
                "linewidth": 2
            },
            seed=42,
            ax=ax
        )

        ax.set_title(
            "Sambandet mellan ålder och blodtryck"
        )

        ax.set_xlabel("Ålder (år)")
        ax.set_ylabel("Systoliskt blodtryck (mmHg)")
        ax.grid(alpha=0.2)

        fig.tight_layout()

        return fig

    def plot_disease_by_age(self, interval=10):
        """
        Visualiserar sjukdomsandelen per åldersgrupp.

        Parametrar:
            interval: Åldersgruppernas storlek i år.

        Returnerar:
            En Matplotlib-figur med stapeldiagram.
        """

        result = self.get_age_group_statistics(
            interval
        )

        fig, ax = plt.subplots(figsize=(11, 6))

        sns.barplot(
            data=result,
            x="age_group",
            y="sjukdomsandel_procent",
            color="#89C5B5",
            errorbar=None,
            ax=ax
        )

        ax.set_title(
            "Sjukdomsandel per åldersgrupp"
        )

        ax.set_xlabel("Åldersgrupp (år)")
        ax.set_ylabel("Andel med sjukdom (%)")

        for container in ax.containers:
            ax.bar_label(
                container,
                fmt="%.1f%%",
                padding=3
            )

        ax.margins(y=0.15)
        ax.tick_params(axis="x", rotation=30)
        ax.grid(axis="y", alpha=0.2)

        fig.tight_layout()

        return fig

    def generate_summary(self):
        """
        Skapar en sammanfattning av hälsodatan.

        Returnerar:
            En dictionary med centrala resultat.
        """

        summary = {
            "Antal deltagare": len(self.df),

            "Medelålder (år)": round(
                self.df["age"].mean(), 2
            ),

            "Medelblodtryck (mmHg)": round(
                self.df["systolic_bp"].mean(), 2
            ),

            "Medelkolesterol": round(
                self.df["cholesterol"].mean(), 2
            ),

            "Sjukdomsandel (%)": round(
                self.get_disease_rate() * 100, 2
            ),

            "Andel rökare (%)": round(
                self.df["smoker"].dropna()
                .eq("Yes").mean() * 100, 2
            ),

            "Korrelation ålder och blodtryck": round(
                self.df["age"].corr(
                    self.df["systolic_bp"]
                ), 3
            )
        }

        return summary

    def __init__(self, df):
        self.df = df

    def compare_regression_models(
        self,
        test_size=0.20,
        random_state=42
    ):
        """
        Jämför enkel och multipel linjär regression
        samt en baslinjemodell.

        Parametrar:
            test_size: Andel observationer för test.
            random_state: Slumptillstånd för uppdelning.

        Returnerar:
            En DataFrame med MAE, RMSE och R².
        """

        columns = [
            "age",
            "weight",
            "height",
            "cholesterol",
            "sex",
            "smoker",
            "systolic_bp"
        ]

        data = self.df[columns].dropna().copy()

        if not data["sex"].isin(["F", "M"]).all():
            raise ValueError("Ogiltiga värden i sex.")

        if not data["smoker"].isin(["No", "Yes"]).all():
            raise ValueError("Ogiltiga värden i smoker.")

        data["sex_encoded"] = data["sex"].map({
            "F": 0,
            "M": 1
        })

        data["smoker_encoded"] = data["smoker"].map({
            "No": 0,
            "Yes": 1
        })

        features = [
            "age",
            "weight",
            "height",
            "cholesterol",
            "sex_encoded",
            "smoker_encoded"
        ]

        X = data[features]
        y = data["systolic_bp"]

        X_train, X_test, y_train, y_test = (
            train_test_split(
                X,
                y,
                test_size=test_size,
                random_state=random_state
            )
        )

        simple = LinearRegression()
        simple.fit(X_train[["age"]], y_train)

        multiple = LinearRegression()
        multiple.fit(X_train, y_train)

        predictions = {
            "Baslinje": np.full(
                len(y_test),
                y_train.mean()
            ),

            "Enkel regression": simple.predict(
                X_test[["age"]]
            ),

            "Multipel regression": multiple.predict(
                X_test
            )
        }

        results = []

        for name, prediction in predictions.items():

            results.append({
                "Modell": name,

                "MAE": mean_absolute_error(
                    y_test, prediction
                ),

                "RMSE": np.sqrt(
                    mean_squared_error(
                        y_test, prediction
                    )
                ),

                "R²": r2_score(
                    y_test, prediction
                )
            })

        return pd.DataFrame(results).set_index(
            "Modell"
        )

    