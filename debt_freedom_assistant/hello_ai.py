
import os
from google import genai

# Create AI client
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Get input from user
question = input("Ask anything: ")

# Send prompt to AI
# response = client.models.generate_content(
#     model="gemini-3.8-flash",
#     contents="Hello AI! Introduce yourself."
# )
# Send request to Gemini
response = client.interactions.create(
    model="gemini-3.8-flash",
    input=question
)

# Display AI response
print("AI Response:")
print(response.output_text)
