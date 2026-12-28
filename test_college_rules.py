from pathlib import Path
from agents import answerer_agent

# Read college rules
rules_path = Path(__file__).parent / "college_rules.txt"

with open(rules_path, "r", encoding="utf-8") as file:
    rules = file.read()

# Create a document chunk
chunks = [
    {
        "source": "college_rules.txt",
        "page": 1,
        "text": rules
    }
]

# Ask a question
question = "What is the minimum attendance requirement?"

# Call CampusMate Answerer Agent
answer = answerer_agent(question, chunks)

print("Question:", question)
print("CampusMate:", answer)