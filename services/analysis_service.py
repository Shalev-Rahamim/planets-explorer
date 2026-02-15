import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import random


# * Class AnalysisService page
# * __init__: Initializes question registry & plots dir
# * _run_question: Runs logic, saves plot, returns results
# * _get_questions_list: Returns IDs & titles for menu
# * _question_1_discoveries: Analyzes discoveries per year
# * _question_2_method: Analyzes counts by method
# * _question_3_orbital_period: Analyzes orbital period distribution
# * _question_4_mass: Analyzes planet mass distribution
# * _question_5_methods_mass: Analyzes avg mass by method
#*  _get_funny_travel_recommendation:


class AnalysisService:
    def __init__(self, data_service):
        self.data_service = data_service
        self.plots_dir = "static/plots"
        self.questions_registry = {
            1: {
                "title": "Discoveries per Year",
                "description": "Top 10 years with the most planet discoveries.",
                "method": self._question_1_discoveries,
            },
            2: {
                "title": "Counts by Method",
                "description": "Top 10 methods used to discover planets.",
                "method": self._question_2_method,
            },
            3: {
                "title": "Orbital Period Distribution",
                "description": "Log-scale histogram showing the distribution of orbital periods.",
                "method": self._question_3_orbital_period,
            },
            4: {
                "title": "Mass Distribution",
                "description": "Log-scale histogram showing the distribution of planet masses.",
                "method": self._question_4_mass,
            },
            5: {
                "title": "Detection Method vs Average Mass",
                "description": "Average planet mass (in Jupiter Masses) for methods that provide mass data.",
                "method": self._question_5_methods_mass,
            },
        }

    def _run_question(self, question_id):
        question_entry = self.questions_registry.get(question_id)
        if not question_entry:
            return None
        title, table_html, plot_filename = question_entry["method"]()
        description = question_entry["description"]

        return title, description, table_html, plot_filename

    def _get_questions_list(self):
        return [
            {"id": k, "title": v["title"]} for k, v in self.questions_registry.items()
        ]

    def _question_1_discoveries(self):
        df = self.data_service._get_df()
        top_10_years = (
            df.groupby("year")["number"].count().sort_values(ascending=False).head(10)
        )
        plot_data = top_10_years.sort_index()
        plt.figure(figsize=(10, 6))
        plot_data.plot(kind="line", marker="o")
        plt.title("Discoveries per Year")

        filename = "question_1.png"
        plt.savefig(f"{self.plots_dir}/question_1.png")
        plt.close()
        return (
            "Discoveries per Year (Top 10)",
            top_10_years.to_frame().to_html(classes="table table-striped"),
            filename,
        )

    def _question_2_method(self):
        df = self.data_service._get_df()
        top_10_methods = (
            df.groupby("method")["number"].count().sort_values(ascending=False).head(10)
        )
        plt.figure(figsize=(10, 6))
        top_10_methods.plot(kind="bar", color="salmon")

        plt.title("Top 10 Discovery Methods", fontsize=14)
        plt.xlabel("Method")
        plt.ylabel("Count")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        filename = "question_2.png"
        plt.savefig(f"{self.plots_dir}/{filename}")
        plt.close()
        return (
            "Counts by Method (Top 10)",
            top_10_methods.to_frame().to_html(classes="table table-striped"),
            filename,
        )

    def _question_3_orbital_period(self):
        df = self.data_service._get_df()
        orbital_series = df["orbital_period"].dropna()
        avg_value = orbital_series.mean()
        plt.figure(figsize=(10, 6))
        bins = np.logspace(
            np.log10(orbital_series.min()), np.log10(orbital_series.max()), 30
        )
        plt.hist(orbital_series, bins=bins, color="teal", edgecolor="black", alpha=0.8)
        plt.xscale("log")

        plt.title("Distribution of Orbital Periods (Log Scale)", fontsize=14)
        plt.xlabel("Days (Logarithmic Scale)", fontsize=12)
        plt.ylabel("Frequency (Number of Planets)", fontsize=12)
        plt.grid(True, which="both", ls="-", alpha=0.2)

        filename = "question_3.png"
        plt.savefig(f"{self.plots_dir}/{filename}")
        plt.close()
        return (
            "Orbital Period Distribution",
            f"The average orbital period is {avg_value:.2f} days. (Showing log distribution to include extreme values).",
            filename,
        )

    def _question_4_mass(self):  # * Mass Distribution
        df = self.data_service._get_df()
        mass_series = df["mass"].dropna()
        avg_value = mass_series.mean()
        plt.figure(figsize=(10, 6))
        bins = np.logspace(np.log10(mass_series.min()), np.log10(mass_series.max()), 30)
        plt.hist(mass_series, bins=bins, color="teal", edgecolor="black", alpha=0.8)
        plt.xscale("log")

        plt.title("Distribution of mass planets (Log Scale)", fontsize=14)
        plt.xlabel("Mass (Logarithmic Scale)", fontsize=12)
        plt.ylabel("Frequency (Number of Planets)", fontsize=12)
        plt.grid(True, which="both", ls="-", alpha=0.2)

        filename = "question_4.png"
        plt.savefig(f"{self.plots_dir}/{filename}")
        plt.close()
        return (
            "Mass Distribution",
            f"The average Mass is {avg_value:.2f} . (Showing log distribution to include extreme values).",
            filename,
        )

    def _question_5_methods_mass(self):
        df = self.data_service._get_df()
        top_10_methods = (
            df.dropna(subset=["mass"])
            .groupby("method")["mass"]
            .mean()
            .sort_values(ascending=False)
            .head(10)
        )

        plt.figure(figsize=(10, 6))
        top_10_methods.plot(kind="bar", color="salmon")
        plt.title("Average Planet Mass by Method", fontsize=14)
        plt.xlabel("Method")
        plt.ylabel("Average Mass (Jupiter Mass - $M_J$)")
        plt.xticks(rotation=45, ha="right")
        plt.tight_layout()

        filename = "question_5.png"
        plt.savefig(f"{self.plots_dir}/{filename}")
        plt.close()

        summary_df = top_10_methods.to_frame(name="Average Mass (MJ)")
        summary_df.index.name = "Discovery Method"

        return (
            "Method vs Average Mass",
            summary_df.to_html(classes="table table-striped table-hover"),
            filename,
        )

    def get_funny_travel_recommendation(self):
        df = self.data_service._get_df()
        planet = df.sample(1).iloc[0]

        name = planet["method"] + " Planet"
        dist = planet["distance"]
        year = planet["year"]

        jokes = []

        if dist > 1000:
            jokes.append(
                f"It's a bit far ({dist} parsecs). Don't ask 'Are we there yet?'."
            )
        elif dist < 100:
            jokes.append(
                f"Basically neighbors! Only {dist} parsecs away. Good for a weekend trip."
            )
        else:
            jokes.append(f"A reasonable commute of {dist} parsecs.")

        if year < 2005:
            jokes.append("Ancient history. Hipsters love this place.")
        elif year > 2012:
            jokes.append("Freshly discovered! Still smells like new telescope.")

        titles = [
            "⭐ The Perfect Getaway!",
            "💀 Enter at Your Own Risk",
            "🚀 5-Star Uber Ride",
            "🥶 Pack a Sweater",
        ]

        return {
            "title": random.choice(titles),
            "name": name,
            "year": int(year),
            "distance": dist,
            "review": " ".join(jokes),
        }
