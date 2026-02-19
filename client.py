import pandas as pd
import requests
import io

class ArticleAlpha:
    """Client for the ArticleAlpha Market Attention API."""
    
    BASE_URL = "https://articlealpha.com/api/v1"
    # We add a custom User-Agent to satisfy Cloudflare/CDN security filters
    HEADERS = {
        "User-Agent": "ArticleAlpha-Python-Client/0.1.0 (contact: info@articlealpha.com)"
    }

    @classmethod
    def get_timeseries(cls):
        """
        Fetches the bulk daily time-series for all tracked stocks.
        Returns:
            pd.DataFrame: Columns [Ticker, Date, Views, Smoothed Views, Baseline (30d), Multiplier, Edits]
        """
        url = f"{cls.BASE_URL}/market/timeseries.csv"
        try:
            # We fetch via requests first to include the headers, then pass to pandas
            response = requests.get(url, headers=cls.HEADERS)
            response.raise_for_status() # Raise error for 403, 404, etc.
            
            df = pd.read_csv(io.StringIO(response.text))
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
            response = requests.get(url, headers=cls.HEADERS)
            response.raise_for_status()
            
            # Use json() directly and convert to DataFrame
            data = response.json()
            # Normalize nested 'stats' keys if necessary
            return pd.json_normalize(data)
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
        try:
            response = requests.get(url, headers=cls.HEADERS)
            if response.status_code == 200:
                return response.json()
            return None
        except:
            return None
