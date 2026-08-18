from langgraph.graph import StateGraph, START, END

from .state import StockState
from .data_fetcher import fetch_stock_data
from .indicators import calculate_indicators
from .recommendation import generate_recommendation
from .report import generate_report


def check_error(state: StockState) -> str:
    """Check whether the current state contains an error."""

    if state.get("error"):
        return "error"

    return "success"


# Create the graph
builder = StateGraph(StockState)

# Add nodes
builder.add_node("fetch_data", fetch_stock_data)
builder.add_node("calculate_indicators", calculate_indicators)
builder.add_node("recommendation", generate_recommendation)
builder.add_node("generate_report", generate_report)

# Start → Fetch data
builder.add_edge(START, "fetch_data")

# Fetch data → either error or indicators
builder.add_conditional_edges(
    "fetch_data",
    check_error,
    {
        "success": "calculate_indicators",
        "error": END
    }
)

# Indicators → either error or recommendation
builder.add_conditional_edges(
    "calculate_indicators",
    check_error,
    {
        "success": "recommendation",
        "error": END
    }
)

# Recommendation → either error or report
builder.add_conditional_edges(
    "recommendation",
    check_error,
    {
        "success": "generate_report",
        "error": END
    }
)

# Report → END
builder.add_conditional_edges(
    "generate_report",
    check_error,
    {
        "success": END,
        "error": END
    }
)

# Compile the graph
stock_analysis_agent = builder.compile()
