from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow frontend connection
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Agent 1: Algorithm Agent
# -------------------------------
def bubble_sort_agent(arr):
    steps = []
    explanation = []

    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            explanation.append(f"Comparing {arr[j]} and {arr[j+1]}")
            
            if arr[j] > arr[j+1]:
                explanation.append(f"Swapping {arr[j]} and {arr[j+1]}")
                arr[j], arr[j+1] = arr[j+1], arr[j]
            
            steps.append(arr.copy())

    return steps, explanation

# -------------------------------
# Agent 2: Explanation Agent
# -------------------------------
def explanation_agent(explanations):
    return " → ".join(explanations)

# -------------------------------
# API Route
# -------------------------------
@app.get("/simulate")
def simulate(input_data: str):
    arr = list(map(int, input_data.split(",")))

    steps, explanation = bubble_sort_agent(arr)
    final_explanation = explanation_agent(explanation)

    return {
        "steps": steps,
        "explanation": final_explanation
    }