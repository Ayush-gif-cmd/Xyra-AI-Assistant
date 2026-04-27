import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client()
chat = client.chats.create(model='gemini-2.5-flash')
response = chat.send_message("Say hi!")
print(response.text)
