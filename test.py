from google import genai

client = genai.Client(
    api_key="Gemini_API_KEY"
)
for model in client.models.list():
    print(model.name)
try:
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents="Say Hello"
    )

    print(response.text)

except Exception as e:
    print(e)