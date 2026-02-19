# ArticleAlpha Python Client 📈

The official Python wrapper for the [ArticleAlpha](https://articlealpha.com) API. 

ArticleAlpha tracks investor curiosity by monitoring Wikipedia pageview trends for thousands of global stocks. This library allows data scientists and analysts to pull that "Attention Data" directly into Pandas for behavioral finance research.

## Installation

```bash
pip install articlealpha
```

## Quick Start

### 1. Load Full Market History
The most common use case is pulling the daily time-series for all tracked symbols.

```python
from articlealpha import ArticleAlpha

# Returns a Pandas DataFrame
df = ArticleAlpha.get_timeseries()

print(df.head())
# Columns: [Ticker, Date, Raw Views, Smoothed Views, Baseline (30d), Multiplier, Wiki Edits]
```

### 2. Get Market Snapshot (Heatmap Data)
Get the latest metrics and "Heat Scores" for the current day.

```python
summary = ArticleAlpha.get_summary()
top_movers = summary.sort_values('stats.multiplier', ascending=False)
```

### 3. Get Ticker Metadata
Fetch Wikipedia extracts, thumbnails, and related company facts.

```python
nvda_info = ArticleAlpha.get_ticker_details("NVDA")
print(nvda_info['description']['extract'])
```

## ⚖️ Data Source & Attribution

This project utilizes data from the **Wikimedia Metrics API**.

- **Source:** [Wikimedia REST API](https://wikimedia.org/api/rest_v1/)
- **License:** Data is sourced from Wikipedia and available under the [Creative Commons Attribution-ShareAlike 3.0 Unported License (CC BY-SA 3.0)](https://creativecommons.org/licenses/by-sa/3.0/).
- **Trademark Notice:** Wikipedia® is a registered trademark of the Wikimedia Foundation, Inc. ArticleAlpha is an independent project and is not affiliated with or endorsed by the Wikimedia Foundation.

## Disclaimer
This data is for informational purposes only. ArticleAlpha does not provide investment advice. Wikipedia pageviews represent public interest and curiosity, which may or may not correlate with market performance.

## License
MIT
