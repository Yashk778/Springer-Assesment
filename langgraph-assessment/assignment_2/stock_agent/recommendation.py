from .state import StockState


def generate_recommendation(state: StockState) -> StockState:
    try:
        current_price = state["current_price"]
        sma_10 = state["sma_10"]
        sma_20 = state["sma_20"]
        rsi_14 = state["rsi_14"]

        # BUY condition
        if (
            current_price > sma_10
            and sma_10 > sma_20
            and rsi_14 < 70
        ):
            recommendation = "BUY"

        # SELL condition
        elif (
            current_price < sma_10
            and sma_10 < sma_20
            and rsi_14 > 30
        ):
            recommendation = "SELL"

        # If neither condition is satisfied
        else:
            recommendation = "HOLD"

        return {
            **state,
            "recommendation": recommendation,
            "error": None
        }

    except Exception as e:
        return {
            **state,
            "error": f"Failed to generate recommendation: {str(e)}"
        }