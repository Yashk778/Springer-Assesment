# Stock Market Analysis Agent


## Assignment 2 — LangGraph


A LangGraph-based stock market analysis agent that fetches historical stock data, calculates technical indicators, and generates a rule-based BUY, HOLD, or SELL recommendation.


## Features


- Accepts a stock ticker symbol such as `AAPL` or `MSFT`
- Fetches the last 60 days of historical stock data using `yfinance`
- Calculates:
  - 10-day Simple Moving Average (SMA)
  - 20-day Simple Moving Average (SMA)
  - 14-day Relative Strength Index (RSI)
- Generates BUY / HOLD / SELL recommendations
- Handles invalid tickers and data-fetching errors
- Produces a formatted analysis report
- Demonstrates the complete workflow in a Jupyter notebook


## Agent Architecture


The agent is implemented using LangGraph.


```text
START
  |
  v
Fetch Stock Data
  |
  |-- Error --> END
  |
  v
Calculate Indicators
  |
  |-- Error --> END
  |
  v
Generate Recommendation
  |
  |-- Error --> END
  |
  v
Generate Report
  |
  v
END
LangGraph Components
State — Stores the ticker, stock data, calculated indicators, recommendation, report, and errors.
Nodes — Individual processing functions for fetching data, calculating indicators, generating recommendations, and formatting the report.
Edges — Define the execution order between nodes.
Conditional Edges — Check for errors and stop the workflow when necessary.
Technical Indicators
1. Simple Moving Average

The project calculates two moving averages:

SMA 10 — Average closing price over the previous 10 trading days.
SMA 20 — Average closing price over the previous 20 trading days.

The moving averages are calculated using Pandas rolling windows.

2. Relative Strength Index

RSI is calculated over 14 periods.

The RSI is commonly interpreted as:

RSI below 30 → Oversold
RSI between 30 and 70 → Neutral
RSI above 70 → Overbought
Recommendation Logic

The recommendation is deterministic and based on the calculated indicators.

BUY
Current Price > SMA 10
AND
SMA 10 > SMA 20
AND
RSI < 70
SELL
Current Price < SMA 10
AND
SMA 10 < SMA 20
AND
RSI > 30
HOLD

If neither the BUY nor SELL condition is satisfied:

HOLD

The recommendation system is rule-based and is intended only for this educational project.

Error Handling

The agent handles invalid tickers and data-fetching problems without crashing.

For example, an invalid ticker such as:

XYZABC123

is detected when no stock data is returned.

The workflow stores the error in the shared state and uses LangGraph conditional edges to stop further processing safely.

Example:

START
  |
  v
Fetch Stock Data
  |
  v
Invalid Ticker
  |
  v
Error
  |
  v
END
Project Structure
langgraph-assesment/
|
├── assignment_1/
|
├── assignment_2/
│   |
│   ├── stock_agent/
│   │   ├── __init__.py
│   │   ├── state.py
│   │   ├── data_fetcher.py
│   │   ├── indicators.py
│   │   ├── recommendation.py
│   │   ├── report.py
│   │   └── graph.py
│   |
│   └── stock_analysis_demo.ipynb
|
├── requirements.txt
└── README.md
Installation
1. Clone the repository
git clone https://github.com/<your-username>/<your-repository>.git
cd <your-repository>
2. Create a virtual environment
Windows
python -m venv venv
venv\Scripts\activate
Mac/Linux
python -m venv venv
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
Running the Demonstration

Navigate to the Assignment 2 directory:

cd assignment_2

Start Jupyter Notebook:

jupyter notebook

Open:

stock_analysis_demo.ipynb

The notebook demonstrates:

AAPL stock analysis
MSFT stock analysis
Invalid ticker error handling
Example Output
==================================================
           STOCK MARKET ANALYSIS
==================================================


Ticker: AAPL


Current Price : $305.93
SMA (10-day)  : $307.62
SMA (20-day)  : $318.43
RSI (14-day)  : 25.98


Recommendation: HOLD


--------------------------------------------------
Technical Analysis:
- Price vs SMA 10: Below
- Price vs SMA 20: Below
- SMA 10 vs SMA 20: Below
- RSI Status: Oversold


==================================================
Technologies Used
Python
LangGraph
Pandas
yfinance
Jupyter Notebook
Testing

The implementation was tested using:

AAPL — Valid ticker and successful analysis
MSFT — Valid ticker and successful analysis
XYZABC123 — Invalid ticker and graceful error handling

The agent successfully completes the analysis for valid tickers and terminates safely when stock data cannot be retrieved.
