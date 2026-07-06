def build_business_context(metrics: dict, schema: dict) -> str:
    """
    Builds a well-structured text prompt for Gemini containing business summary,
    dataset information, and instructions for analysis.

    Args:
        metrics (dict): Dictionary of business summary metrics containing:
            - "Total Sales"
            - "Total Profit"
            - "Total Orders"
            - "Total Quantity"
        schema (dict): Dictionary mapping business concepts (e.g., sales, profit)
            to their detected column names.

    Returns:
        str: The fully formatted prompt.
    """
    total_sales = metrics.get("Total Sales", 0)
    total_profit = metrics.get("Total Profit", 0)
    total_orders = metrics.get("Total Orders", 0)
    total_quantity = metrics.get("Total Quantity", 0)

    # 1. Business Summary
    business_summary = (
        "Business Summary:\n"
        f"- Total Sales: ${total_sales:,.2f}\n"
        f"- Total Profit: ${total_profit:,.2f}\n"
        f"- Total Orders: {total_orders:,}\n"
        f"- Total Quantity: {total_quantity:,}"
    )

    # 2. Dataset Information
    schema_lines = []
    for concept, column in schema.items():
        col_display = column if column else "Not Found"
        schema_lines.append(f"- {concept.title()}: {col_display}")
    
    dataset_info = "Dataset Information:\n" + "\n".join(schema_lines)

    # 3. Instructions for Gemini
    instructions = (
        "You are a senior business consultant.\n\n"
        "Analyze this business and provide the analysis using Markdown headings formatted exactly like this:\n\n"
        "# Executive Summary\n\n"
        "# Business Strengths\n\n"
        "# Weaknesses\n\n"
        "# Business Risks\n\n"
        "# Growth Opportunities\n\n"
        "# Recommended Action Plan"
    )

    # Combine into a single formatted string
    prompt = (
        f"{business_summary}\n\n"
        f"{dataset_info}\n\n"
        f"{instructions}"
    )
    
    return prompt
