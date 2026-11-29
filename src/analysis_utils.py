import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def load_data(file_path):
    """
    Läser in ett CSV-dataset med Pandas.

    Parametrar:
        file_path: Sökvägen till CSV-filen.

    Returnerar:
        En DataFrame med hälsodata.
    """
    df = pd.read_csv(file_path)
    return df

def calculate_statistics(df):
    """
    Beräknar beskrivande statistik för hälsodata.

    Parametrar:
        df: En DataFrame med hälsodata.

    Returnerar:
        En tabell med medelvärde, median,
        minsta och högsta värde.
    """

    columns = [
        "age",
        "weight",
        "height",
        "systolic_bp",
        "cholesterol"
    ]

    statistics = df[columns].agg(
        ["mean", "median", "min", "max"]
    )

    return statistics.round(2)

def calculate_disease_rate(df):
    """
    Beräknar andelen deltagare med sjukdom.

    Parametrar:
        df: En DataFrame med kolumnen disease.

    Returnerar:
        Sjukdomsandelen som ett tal mellan 0 och 1.
    """

    disease_rate = df["disease"].mean()

    return disease_rate

def plot_blood_pressure(df):
    """
    Skapar ett histogram över systoliskt blodtryck.

    Parametrar:
        df: En DataFrame med hälsodata.

    Returnerar:
        En Matplotlib-figur med histogrammet.
    """

    fig, ax = plt.subplots(figsize=(10, 6))

    sns.histplot(
        data=df,
        x="systolic_bp",
        bins=20,
        color="steelblue",
        edgecolor="white",
        ax=ax
    )

    ax.set_title(
        "Fördelning av systoliskt blodtryck",
        fontsize=15
    )

    ax.set_xlabel("Systoliskt blodtryck (mmHg)")
    ax.set_ylabel("Antal deltagare")

    fig.tight_layout()

    return fig


class HealthAnalyzer:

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
