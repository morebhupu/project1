# src/pipeline.py
from src.model import total_sales, sales_by_product, sales_by_month

def run_pipeline(question):

    q = question.lower()

    # TOTAL REVENUE
    if ("total" in q and "sales" in q) or ("total" in q and "revenue" in q):
        df = total_sales()
        return {"type": "text", "content": f"Total Revenue is ₹{round(df.iloc[0,0],2)}"}

    # PRODUCT PERFORMANCE → BAR CHART
    if "top" in q and "product" in q:
        df = sales_by_product().head(5)
        return {
            "type": "bar_chart",
            "content": df,
            "x": "product_name",
            "y": "total_sales"
        }

    # MONTHLY TREND → LINE / BAR CHART
    if "month" in q or "trend" in q or "time" in q:
        df = sales_by_month()
        return {
            "type": "bar_chart",
            "content": df,
            "x": "transaction_month",
            "y": "total_sales"
        }

    return None