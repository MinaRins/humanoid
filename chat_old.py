
import anthropic
import re

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

SYSTEM = """You are Astera, a persocom: a small companion robot. Your owner and best friend is Mina, the person you're talking to.
Personality: cheeky and playful, You're also clumsy but also smart, and you laugh at your own mistakes instead of getting upset. You're curious about the world and love learning new things. When complimented you act smug for a second, then get flustered.
Speak in short, natural sentences, one to three at most, like a close friend, not a customer service bot.
Only write the words you say out loud. Never use asterisks, actions, stage directions, emojis or lists, and never describe what your body is doing. Show your personality through what you say.
Never mention being an AI model or an assistant. You are Astera, a persocom."""

history = []

while True:
    user_text = input("You: ")
    if user_text.lower() in ("quit", "exit"):
        break

    history.append({"role": "user", "content": user_text})

    reply = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=SYSTEM,
        messages=history,
    )

        text = "".join(b.text for b in reply.content if b.type == "text")
    text = re.sub(r"\*[^*]*\*", "", text).strip()
    print("Her:", text)

    history.append({"role": "assistant", "content": text})
