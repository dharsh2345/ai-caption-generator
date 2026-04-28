from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generator_captions(brand,topic,platform):
    prompt=f"generate a caption for {brand} about {topic} for {platform}"
    chat=client.chat.completions.create(messages=[{"role":"user",  "content":prompt}], model="llama-3.3-70b-versatile")
    reply = chat.choices[0].message.content
    return reply

