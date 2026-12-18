
from mcp.server.fastmcp import FastMCP

from expense_manager import (
    add_expense,
    view_expenses,
    search_by_category,
    calculate_total,
    highest_expense,
    delete_expense,
    category_summary
)

# Create MCP server
mcp = FastMCP("Expense Tracker")


# Tool 1: Add expense
@mcp.tool()
def add_expense_tool(category: str, amount: float, description: str) -> str:
    """Add a new expense with category, amount and description."""
    return str(add_expense(category, amount, description))


# Tool 2: View all expenses
@mcp.tool()
def view_expenses_tool():
    """View all recorded expenses."""
    return str(view_expenses())


# Tool 3: Search by category
@mcp.tool()
def search_by_category_tool(category: str):
    """Find all expenses belonging to a particular category."""
    return str(search_by_category(category))


# Tool 4: Calculate total
@mcp.tool()
def calculate_total_tool(category: str = "") -> str:
    """Calculate total expenses. Provide a category for category-wise total, or leave it empty for all expenses."""
    return str(calculate_total(category))


# Tool 5: Highest expense
@mcp.tool()
def highest_expense_tool():
    """Find the highest individual expense."""
    return str(highest_expense())


# Tool 6: Delete expense
@mcp.tool()
def delete_expense_tool(expense_id: int) -> str:
    """Delete an expense using its expense ID."""
    return str(delete_expense(expense_id))


# Tool 7: Category summary
@mcp.tool()
def category_summary_tool():
    """Show total spending for each expense category."""
    return str(category_summary())


# Start MCP server
if __name__ == "__main__":
    mcp.run()
