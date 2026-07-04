import pandas as pd
import plotly.express as px


class ChartManager:

    @staticmethod
    def jobs_by_company(jobs):

        if not jobs:
            return None

        df = pd.DataFrame(jobs)

        counts = (
            df["company"]
            .value_counts()
            .reset_index()
        )

        counts.columns = [
            "Company",
            "Jobs"
        ]

        fig = px.bar(
            counts,
            x="Company",
            y="Jobs",
            title="Jobs Per Company"
        )

        return fig

    @staticmethod
    def jobs_by_location(jobs):

        if not jobs:
            return None

        df = pd.DataFrame(jobs)

        counts = (
            df["location"]
            .value_counts()
            .reset_index()
        )

        counts.columns = [
            "Location",
            "Jobs"
        ]

        fig = px.pie(
            counts,
            names="Location",
            values="Jobs",
            title="Jobs By Location"
        )

        return fig