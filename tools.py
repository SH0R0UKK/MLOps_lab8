async def fetch_stock_data(ticker: str) -> str:
    """
    Fetches "live" stock market data and recent news headlines for a given company ticker symbol.
    Useful for getting factual financial information.
    """
    print(f"\n--- [TOOL CALLED] Fetching data for: {ticker.upper()} ---")
    
    # Simulated data for the lab scenario
    if ticker.upper() == "NVDA":
        return (
            "Market Data: NVDA (NVIDIA Corp) is trading at $135.50, up 2.5% today. "
            "Recent News: Analysts upgrade price target citing strong data center AI chip demand; "
            "Upcoming earnings report expected to show significant year-over-year growth."
        )
    elif ticker.upper() == "TSLA":
        return (
            "Market Data: TSLA (Tesla Inc) is trading at $175.20, down 1.1% today. "
            "Recent News: Production delays reported in European factory; "
            "New Full Self-Driving beta version released to select users."
        )
    else:
        return f"No data found for ticker: {ticker}"