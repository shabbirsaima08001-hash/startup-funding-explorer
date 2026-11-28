# Startup Funding Explorer

A Python tool that looks at a startup funding table and answers simple **venture capital (VC)** questions. It makes a short summary and 4 charts.

## Questions it answers
- Which sectors receive the most money?
- Which countries have the most deals?
- How big is a normal funding round at each stage (Pre-seed, Seed, Series A, Series B)?
- How does total funding change from year to year?

## Tools
Python 3, pandas, matplotlib

## How to run
```bash
pip install -r requirements.txt
python generate_data.py   # makes fake startups.csv (300 startups)
python explorer.py        # prints the summary and saves charts in /charts
```

## Output
Charts are saved in the `charts` folder:
- `funding_by_sector.png`
- `deals_by_country.png`
- `median_round_by_stage.png`
- `funding_by_year.png`

## What I practised
- Data grouping and summaries with pandas (`groupby`, `agg`)
- Making clear charts
- Thinking like a VC analyst: sector trends, stage sizes, geography

## Important
All data is **fake**. It is made by `generate_data.py`. You can replace `startups.csv` with a real public dataset that has the same columns.

## Ideas to improve
- Add a Streamlit dashboard
- Add a filter by year or stage
- Test with a real public dataset
