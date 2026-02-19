import pandas as pd
import requests

class ArticleAlpha:
    """Client for the ArticleAlpha Market Attention API."""
    
    BASE_URL = "https://articlealpha.com/api/v1"

    @classmethod
    def get_timeseries(cls):
        """
        Fetches the bulk daily time-series for all tracked stocks.
        Returns:
            pd.DataFrame: Columns [Ticker, Date, Views, Smoothed Views, Baseline (30d), Multiplier, Edits]
        """
        url = f"{cls.BASE_URL}/market/timeseries.csv"
        try:
            df = pd.read_csv(url)
            df['Date'] = pd.to_datetime(df['Date'])
            return df
        except Exception as e:
            raise ConnectionError(f"Failed to fetch data from ArticleAlpha API: {e}")

    @classmethod
    def get_summary(cls):
        """
        Fetches the latest market snapshot/heatmap data.
        Returns:
            pd.DataFrame: Latest metrics for all symbols.
        """
        url = f"{cls.BASE_URL}/market/summary.json"
        try:
            return pd.read_json(url)
        except Exception as e:
            raise ConnectionError(f"Failed to fetch summary from ArticleAlpha API: {e}")

    @classmethod
    def get_ticker_details(cls, symbol):
        """
        Fetches deep metadata and related pages for a specific stock.
        Args:
            symbol (str): The stock ticker (e.g., 'AAPL')
        """
        url = f"{cls.BASE_URL}/ticker/{symbol.upper()}.json"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        else:
            return None
