from groq import Groq

import os 
api_key=os.getenv("GROQ_API_KEY")
client=Groq(api_key=api_key)
completion = client.chat.completions.create(
    model="qwen/qwen3.6-27b",
    messages=[
      {
        "role": "user",
        "content": ""
      }
    ],
    temperature=0.6,
    max_completion_tokens=4096,
    top_p=0.95,
    reasoning_effort="default",
    stream=True,
    stop=None
)

for chunk in completion:
    print(chunk.choices[0].delta.content or "", end="")