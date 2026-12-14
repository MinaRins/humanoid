import re
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

with open("system_prompt.txt") as f:
    SYSTEM = f.read().strip()

history = []

while True:
    user_text = input("You: ").strip()
    if user_text.lower() in ("quit", "exit"):
        break
    if not user_text:
        continue

    history.append({"role": "user", "content": user_text})

    reply = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=SYSTEM,
        messages=history,
    )

    text = "".join(b.text for b in reply.content if b.type == "text")
    text = re.sub(r"\*[^*]*\*", "", text).strip()

    if not text:
        history.pop()
        print("(no reply, try again)")
        continue

    print("Her:", text)
    history.append({"role": "assistant", "content": text})
