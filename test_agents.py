from agents import (router_agent, answerer_agent, verifier_agent,
                    calculator_agent, chat_agent)

chunks = [{"source": "rules.pdf", "page": 3,
           "text": "Students must maintain at least 75% attendance to sit for exams."}]

print("=== ROUTER ===")
for q in ["hi",
          "what is the arrear rule",
          "I attended 40 of 50 classes, what percent"]:
    print(f"{q!r} -> {router_agent(q)}")

print("\n=== CALCULATOR ===")
print("Expect 80.0%:")
print(calculator_agent("I attended 40 of 50 classes, what percent"))
print("Expect CGPA 8.57 over 7 credits (4*9 + 3*8 = 60, 60 / 7 = 8.57):")
print(calculator_agent("CGPA: 4 credits grade point 9, 3 credits grade point 8"))
print("Expect a polite error:")
print(calculator_agent("what is the weather"))

print("\n=== ANSWERER ===")
a = answerer_agent("What attendance is needed for exams?", chunks)
print(a)
print(answerer_agent("What is the hostel fee?", chunks))

print("\n=== VERIFIER ===")
print("Good answer, expect PASS:", verifier_agent("attendance?", a, chunks))
print("Bad answer, expect FAIL:",
      verifier_agent("attendance?", "You need 50% attendance.", chunks))

print("\n=== CHAT ===")
print(chat_agent("hi"))