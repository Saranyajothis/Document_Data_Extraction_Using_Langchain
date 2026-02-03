# test_models.py
from langchain_google_genai import ChatGoogleGenerativeAI

gemini = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key="AIza...your_key_here...",
    temperature=0.0,
)

resp = gemini.invoke("Say hi")
print(resp.content)
