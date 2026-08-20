# Luxury Watch Buying & Merchandising Decision Tool

**Live Demo:** [https://luxury-watches.streamlit.app/](https://luxury-watches.streamlit.app/)

This is a Streamlit application built for a Luxury Watch Buying Coordinator at What Goes Around Comes Around (WGACA). It analyzes market data from luxury watch listings to help make informed buying decisions.

## Features
- **Dashboard**: High-level market analytics and distributions.
- **Watch Explorer**: Filter and search through luxury watch listings.
- **Watch Analysis**: Calculate comparable market prices, enter vendor offer prices, and get a calculated "Ideal Buy Price" with a recommendation to BUY, REVIEW, or AVOID.

## Running Locally

1. Create a virtual environment and install dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure the `archive/Watches.csv` file is in the project directory.

3. Run the Streamlit application:
```bash
streamlit run app.py
```

## Disclaimer
> Market analysis is based on publicly available watch-listing data. Buying recommendations and ideal buy prices are calculated estimates for demonstration purposes. This tool does not represent WGACA's actual buying algorithm, prices, or margins.
