# MCP Expense Tracker

A Python-based personal Expense Tracker built using **Model Context Protocol (MCP)**, **Claude Desktop**, and **FastAPI**. The application allows users to manage daily expenses through REST API endpoints and interact with expense-management functions using natural language through Claude Desktop.

## Overview

The MCP Expense Tracker is a beginner-friendly Python project that demonstrates how MCP tools can connect an AI assistant with practical Python functionality.

Users can add, view, search, calculate, and delete expenses using FastAPI endpoints or by asking Claude Desktop questions in natural language.

## Features

- **Add Expenses:** Record expenses with an expense ID, category, amount, and description.
- **View Expenses:** Retrieve all recorded expenses.
- **Category-Based Search:** Find expenses belonging to a particular category.
- **Calculate Total:** Calculate overall or category-specific spending.
- **Highest Expense:** Identify the highest individual expense.
- **Delete Expenses:** Remove an expense using its unique ID.
- **Category Summary:** View total spending grouped by category.
- **Claude Desktop Integration:** Interact with expense-management functions using natural language.
- **REST API:** Access expense-management functionality through FastAPI endpoints.
- **Data Persistence:** Store expense records in a JSON file.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| MCP (Model Context Protocol) | Exposes Python functions as tools |
| FastMCP | Creates the MCP server |
| Claude Desktop | Natural language interaction with MCP tools |
| FastAPI | Builds REST API endpoints |
| Pydantic | Request validation |
| JSON | Persistent expense storage |
| Postman | API endpoint testing |

## Project Structure

```text
mcp-expense-tracker/
│
├── expense_manager.py   # Core expense management functions
├── server.py            # MCP server and tool definitions
├── main.py              # FastAPI application and endpoints
├── requirements.txt     # Project dependencies
├── .gitignore           # Files excluded from Git
└── README.md            # Project documentation
```

The `expenses.json` file is created automatically when the application stores its first expense.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/mcp-expense-tracker.git
```

### 2. Navigate to the project directory

```bash
cd mcp-expense-tracker
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the FastAPI Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

### Available API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | Retrieve all expenses |
| GET | `/expenses/category/{category}` | Search expenses by category |
| GET | `/expenses/total` | Calculate total expenses |
| GET | `/expenses/total?category=Food` | Calculate category-wise total |
| GET | `/expenses/highest` | Find the highest expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |
| GET | `/expenses/summary` | Get category-wise spending summary |

### Example API Request

**POST `/expenses`**

Request body:

```json
{
    "category": "Food",
    "amount": 250,
    "description": "Lunch"
}
```

Example response:

```json
{
    "message": "Expense added successfully..."
}
```

## MCP Server Integration

The project uses FastMCP to expose Python expense-management functions as MCP tools.

### Available MCP Tools

| MCP Tool | Functionality |
|---|---|
| `add_expense_tool` | Add a new expense |
| `view_expenses_tool` | View all expenses |
| `search_by_category_tool` | Search expenses by category |
| `calculate_total_tool` | Calculate total or category-wise expenses |
| `highest_expense_tool` | Find the highest expense |
| `delete_expense_tool` | Delete an expense using its ID |
| `category_summary_tool` | Display category-wise spending |

### Connecting with Claude Desktop

1. Install Claude Desktop.
2. Locate the Claude Desktop configuration file.
3. Add the Expense Tracker MCP server configuration under `mcpServers`.
4. Provide the correct Python executable path and the absolute path to `server.py`.
5. Save the configuration and restart Claude Desktop.
6. Verify that the Expense Tracker tools are available.

Example configuration entry:

```json
"ExpenseTracker": {
    "command": "PATH_TO_PYTHON_EXECUTABLE",
    "args": [
        "ABSOLUTE_PATH_TO_PROJECT/server.py"
    ]
}
```

Replace the placeholder paths with the paths on your computer. If you already have other MCP servers configured, add this entry without removing the existing configurations.

## Example Natural Language Queries

Once connected to Claude Desktop, users can interact with the application using questions such as:

- "Add a food expense of 250 for lunch."
- "Show me all my expenses."
- "What is my total food expense?"
- "Calculate my total expenses."
- "Which is my highest expense?"
- "Show me all my travel expenses."
- "Give me a category-wise spending summary."
- "Delete expense with ID 2."

Claude Desktop invokes the appropriate MCP tools to perform the requested operations.

## Testing

The project was tested using:

- **Postman:** Verified FastAPI endpoints, HTTP methods, request payloads, and API responses.
- **Claude Desktop:** Verified MCP server connectivity, tool availability, and natural language-based expense operations.

## Concepts Demonstrated

- Python functions and modular programming
- Lists and dictionaries for expense management
- Input validation and error handling
- JSON-based data persistence
- REST API development using FastAPI
- MCP server and tool creation using FastMCP
- Integrating Python applications with Claude Desktop
- Natural language interaction with external Python functions

## Future Improvements

- Replace JSON storage with SQLite or PostgreSQL.
- Add monthly and yearly expense reports.
- Implement expense filtering by date.
- Add graphical spending visualizations.
- Introduce user authentication and individual expense records.

## Author

**Abishek Murugan**

- GitHub: [Abishek256](https://github.com/Abishek256)
- LinkedIn: Add your LinkedIn profile URL here

---

If you find this project useful, consider giving the repository a star!
