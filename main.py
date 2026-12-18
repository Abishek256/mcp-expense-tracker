
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from expense_manager import (
    add_expense,
    view_expenses,
    search_by_category,
    calculate_total,
    highest_expense,
    delete_expense,
    category_summary
)

app = FastAPI(title="Expense Tracker API")


# Request model
class ExpenseRequest(BaseModel):
    category: str
    amount: float = Field(gt=0)
    description: str


# Add expense
@app.post("/expenses")
def create_expense(expense: ExpenseRequest):

    result = add_expense(
        expense.category,
        expense.amount,
        expense.description
    )

    if result.startswith("Error:"):
        raise HTTPException(status_code=400, detail=result)

    return {"message": result}


# View all expenses
@app.get("/expenses")
def get_expenses():
    return {"expenses": view_expenses()}


# Search by category
@app.get("/expenses/category/{category}")
def get_expenses_by_category(category: str):

    result = search_by_category(category)

    if isinstance(result, str):
        raise HTTPException(status_code=404, detail=result)

    return {"expenses": result}


# Calculate total
@app.get("/expenses/total")
def get_total(category: str = ""):
    return {"total": calculate_total(category)}


# Highest expense
@app.get("/expenses/highest")
def get_highest_expense():

    result = highest_expense()

    if isinstance(result, str):
        raise HTTPException(status_code=404, detail=result)

    return {"highest_expense": result}


# Delete expense
@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: int):

    result = delete_expense(expense_id)

    if "not found" in result.lower():
        raise HTTPException(status_code=404, detail=result)

    return {"message": result}


# Category summary
@app.get("/expenses/summary")
def get_category_summary():
    return {"summary": category_summary()}
