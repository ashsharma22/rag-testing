import ollama

MODEL = "gemma3:1b"
RULE = "Answer only from the context. If the answer is not there, say 'I don't know'."
CONTEXT = """BUG-101: Checkout test fails with ElementClickInterceptedException.
Root cause: loading spinner covers the Pay button.
Fix: wait until the spinner disappears."""

def ask(prompt):
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0},
    )
    return response["message"]["content"]

def ask_with_context(question):
    # ★ KEY LOGIC: rule + context + question
    return ask(f"{RULE}\nContext: {CONTEXT}\nQuestion: {question}")

print("TEST 1:", ask("What was the root cause of BUG-101?"))
print("TEST 2:", ask_with_context("What was the root cause of BUG-101?"))
print("TEST 3:", ask_with_context("Who fixed BUG-101?"))