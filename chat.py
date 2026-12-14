import re
import subprocess
import sys
import time
import anthropic

client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"
VOICE = "en_US-lessac-medium"
PIPER_MODULE = "piper_tts"

with open("system_prompt.txt") as f:
    SYSTEM = f.read().strip()


def speak(text):
    start = time.time()
    subprocess.run(
        [sys.executable, "-m", PIPER_MODULE, "-m", VOICE, "-f", "reply.wav", "--", text],
        check=True,
    )
    print(f"(piper: {time.time() - start:.1f}s)")
    subprocess.run(["afplay", "reply.wav"])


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
    speak(text)
    history.append({"role": "assistant", "content": text})
