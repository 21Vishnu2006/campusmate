from llm import ask_llm

system_prompt = """
You are CampusMate, a helpful college assistant.
"""

while True:
    user = input("\nYou: ")

    if user.lower() == "exit":
        print("Goodbye!")
        break

    response = ask_llm(system_prompt, user)

    print("\nCampusMate:", response)