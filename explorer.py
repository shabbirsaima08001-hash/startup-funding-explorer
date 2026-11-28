"""Startup Funding Explorer
Reads the funding table and answers simple VC questions:
- Which sectors get the most money?
- Which countries have the most deals?
- How big is a typical round at each stage?
- How does funding change by year?
Output: summary in the terminal + charts in the 'charts' folder.
"""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")          # no window needed
import matplotlib.pyplot as plt

STAGE_ORDER = ["Pre-seed", "Seed", "Series A", "Series B"]


def load(path="startups.csv") -> pd.DataFrame:
    return pd.read_csv(path)


def funding_by_sector(df):
    return (df.groupby("sector")["funding_meur"]
              .agg(total="sum", deals="count", average="mean")
              .round(1).sort_values("total", ascending=False))


def deals_by_country(df):
    return (df.groupby("country")["funding_meur"]
              .agg(deals="count", total="sum").round(1)
              .sort_values("deals", ascending=False))


def median_round_by_stage(df):
    return df.groupby("stage")["funding_meur"].median().reindex(STAGE_ORDER).round(2)


def funding_by_year(df):
    return df.groupby("year")["funding_meur"].sum().round(1)


def make_charts(df, folder="charts"):
    Path(folder).mkdir(exist_ok=True)

    s = funding_by_sector(df)["total"].sort_values()
    s.plot(kind="barh", color="#3b6fb6")
    plt.title("Total funding by sector (million EUR)")
    plt.xlabel("Million EUR")
    plt.tight_layout(); plt.savefig(f"{folder}/funding_by_sector.png", dpi=150); plt.close()

    c = deals_by_country(df)["deals"].sort_values()
    c.plot(kind="barh", color="#4c9f70")
    plt.title("Number of deals by country")
    plt.xlabel("Deals")
    plt.tight_layout(); plt.savefig(f"{folder}/deals_by_country.png", dpi=150); plt.close()

    median_round_by_stage(df).plot(kind="bar", color="#d98c3f")
    plt.title("Median round size by stage (million EUR)")
    plt.ylabel("Million EUR"); plt.xticks(rotation=0)
    plt.tight_layout(); plt.savefig(f"{folder}/median_round_by_stage.png", dpi=150); plt.close()

    funding_by_year(df).plot(kind="line", marker="o", color="#a64ca6")
    plt.title("Total funding by year (million EUR)")
    plt.ylabel("Million EUR")
    plt.tight_layout(); plt.savefig(f"{folder}/funding_by_year.png", dpi=150); plt.close()


def main():
    df = load()
    print("=" * 55)
    print("STARTUP FUNDING EXPLORER")
    print("=" * 55)
    print(f"Startups: {len(df)} | Total funding: {df['funding_meur'].sum():,.0f} million EUR\n")
    print("Funding by sector:\n", funding_by_sector(df), "\n")
    print("Deals by country:\n", deals_by_country(df), "\n")
    print("Median round by stage (million EUR):\n", median_round_by_stage(df), "\n")
    make_charts(df)
    print("Charts saved in the 'charts' folder.")


if __name__ == "__main__":
    main()
