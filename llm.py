import time
import config
from ollama import Client

client = Client(
    host="http://127.0.0.1:11434",
    timeout=300,
    trust_env=False
)


def ask_llm(system, user, temperature=0.1):

    start = time.time()

    try:
        response = client.chat(
            model=config.LLM_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system
                },
                {
                    "role": "user",
                    "content": user
                }
            ],
            options={
                "temperature": temperature,
                "num_predict": 150
            }
        )

        answer = response["message"]["content"].strip()

        if not answer:
            return "I could not generate an answer."

        return answer

    except Exception as e:
        print("OLLAMA ERROR:", type(e).__name__, str(e))
        raise

    #finally:
       # print(f"[OLLAMA] {time.time() - start:.1f}s")