
import os
import uuid

from dotenv import load_dotenv
from typing import TypedDict

from langchain_ollama import ChatOllama

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command


# =====================================================
# 1. LOAD ENVIRONMENT VARIABLES
# =====================================================

load_dotenv()

if not os.getenv("LANGSMITH_API_KEY"):
    raise ValueError("LangSmith API key is missing!")

if os.getenv("LANGSMITH_TRACING", "").lower() != "true":
    raise ValueError("LangSmith tracing is not enabled!")

print("LangSmith tracing enabled")
print("Project:", os.getenv("LANGSMITH_PROJECT"))
print("Agent ID:", os.getenv("LANGSMITH_AGENT_ID"))
print("Environment:", os.getenv("LANGSMITH_AGENT_ENVIRONMENT"))


# =====================================================
# 2. INITIALIZE OLLAMA
# =====================================================

MODEL_NAME = "llama3.2:latest"

llm = ChatOllama(
    model=MODEL_NAME,
    temperature=0
)


# =====================================================
# 3. DEFINE WORKFLOW STATE
# =====================================================

class ExpenseState(TypedDict):
    employee: str
    description: str
    amount: int
    ai_analysis: str
    decision: str
    status: str


# =====================================================
# 4. AI ANALYSIS NODE
# =====================================================

def analyze_expense(state: ExpenseState):

    prompt = f"""
    You are an expense approval assistant.

    Employee: {state['employee']}
    Expense Description: {state['description']}
    Expense Amount: Rs. {state['amount']}

    Analyze whether this expense appears reasonable.
    Give a short recommendation.
    Mention any concerns.
    """

    response = llm.invoke(prompt)

    print("\nAI ANALYSIS:")
    print(response.content)

    return {
        "ai_analysis": response.content
    }


# =====================================================
# 5. HUMAN APPROVAL NODE
# =====================================================

def human_approval(state: ExpenseState):

    decision = interrupt({
        "message": "Human approval required",
        "employee": state["employee"],
        "description": state["description"],
        "amount": state["amount"],
        "ai_analysis": state["ai_analysis"]
    })

    decision = str(decision).lower().strip()

    if decision not in ["approved", "rejected"]:
        raise ValueError("Invalid human approval decision.")

    return {
        "decision": decision
    }


# =====================================================
# 6. APPROVAL NODE
# =====================================================

def approve_expense(state: ExpenseState):

    print("\nExpense approved!")

    return {
        "status": "Expense approved successfully"
    }


# =====================================================
# 7. REJECTION NODE
# =====================================================

def reject_expense(state: ExpenseState):

    print("\nExpense rejected!")

    return {
        "status": "Expense rejected"
    }


# =====================================================
# 8. CHECK EXPENSE AMOUNT
# =====================================================

def check_amount(state: ExpenseState):

    if state["amount"] <= 500:
        return "approve"

    return "human"


# =====================================================
# 9. CHECK HUMAN DECISION
# =====================================================

def check_decision(state: ExpenseState):

    if state["decision"] == "approved":
        return "approve"

    return "reject"


# =====================================================
# 10. CREATE GRAPH
# =====================================================

graph = StateGraph(ExpenseState)

graph.add_node("analyze", analyze_expense)
graph.add_node("human_approval", human_approval)
graph.add_node("approve", approve_expense)
graph.add_node("reject", reject_expense)


# =====================================================
# 11. CONNECT NODES
# =====================================================

graph.add_edge(START, "analyze")

graph.add_conditional_edges(
    "analyze",
    check_amount,
    {
        "approve": "approve",
        "human": "human_approval"
    }
)

graph.add_conditional_edges(
    "human_approval",
    check_decision,
    {
        "approve": "approve",
        "reject": "reject"
    }
)

graph.add_edge("approve", END)
graph.add_edge("reject", END)


# =====================================================
# 12. ADD CHECKPOINTER
# =====================================================

memory = InMemorySaver()

app = graph.compile(
    checkpointer=memory
)


# =====================================================
# 13. GET USER INPUT
# =====================================================

print("\n===== EXPENSE APPROVAL SYSTEM =====")

employee = input("Enter employee name: ").strip()

description = input("Enter expense description: ").strip()

try:
    amount = int(input("Enter expense amount: "))

    if amount <= 0:
        raise ValueError("Expense amount must be greater than zero.")

except ValueError as e:
    raise SystemExit(f"Invalid expense amount: {e}")

if not employee or not description:
    raise SystemExit("Employee and description are required.")


# =====================================================
# 14. LANGSMITH RUN CONFIGURATION
# =====================================================

thread_id = str(uuid.uuid4())

config = {
    "configurable": {
        "thread_id": thread_id
    },

    "run_name": "Expense Approval Agent",

    "tags": [
        "LangGraph",
        "Ollama",
        "Human-in-the-Loop",
        "Expense-Approval"
    ],

    "metadata": {
    "model": MODEL_NAME,
    "expense_amount": amount,
    "application": "Expense Management"
}
}


# =====================================================
# 15. EXECUTE GRAPH
# =====================================================

print("\nExecuting Expense Approval Agent...")

result = app.invoke(
    {
        "employee": employee,
        "description": description,
        "amount": amount,
        "ai_analysis": "",
        "decision": "",
        "status": ""
    },
    config=config
)


# =====================================================
# 16. HUMAN-IN-THE-LOOP
# =====================================================

if result.get("__interrupt__"):

    print("\n===== HUMAN APPROVAL REQUIRED =====")

    print("Employee:", employee)
    print("Amount:", amount)

    approval = input(
        "Enter approved or rejected: "
    ).strip().lower()

    if approval not in ["approved", "rejected"]:
        raise SystemExit("Enter approved or rejected.")

    result = app.invoke(
        Command(resume=approval),
        config=config
    )


# =====================================================
# 17. FINAL RESULT
# =====================================================

print("\n===== FINAL RESULT =====")

print("Employee:", employee)
print("Expense Amount:", amount)
print("Status:", result["status"])

print("\nThread ID:", thread_id)

print("\nCheck LangSmith dashboard for execution traces.")
