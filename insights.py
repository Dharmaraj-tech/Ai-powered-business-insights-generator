def generate_insights(df):
    insights = []

    total_revenue = df['Revenue'].sum()
    total_cost = df['Cost'].sum()
    profit = total_revenue - total_cost

    insights.append(f"Total Revenue: ₹{total_revenue}")
    insights.append(f"Total Profit: ₹{profit}")

    top_product = df.groupby("Product")["Revenue"].sum().idxmax()
    insights.append(f"Top Performing Product: {top_product}")

    avg_sales = df['Sales'].mean()
    if avg_sales < 30:
        insights.append("Sales are below average. Marketing improvement needed.")
    else:
        insights.append("Sales performance is healthy.")

    return insights
