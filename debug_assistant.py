import ollama

def analyse_log(log_text):
    prompt = f"""
You are a senior software engineer.

Return response in this format:

ROOT CAUSE:
...

FIX:
...

SEVERITY:
Low / Medium / High

LOG:
{log_text}
"""

    response = ollama.chat(
        model="llama3",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]


if __name__ == "__main__":
    print("Paste error log:\n")
    log = input()

    print("\nAnalyzing...\n")
    result = analyse_log(log)

    print("\n--- AI Debugging Assistant (Local LLM) ---\n")
    print(result)