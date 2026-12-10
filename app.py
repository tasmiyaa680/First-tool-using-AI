import json
from google import genai
from google.genai import types

client = genai.Client(api_key="YOUR_GEMINI_API_KEY")

def get_product_price(product_name: str) -> str:
    """Look up the price of a product from the local products.json file."""
    with open("products.json", "r") as file:
        prices = json.load(file)
    item = product_name.lower()
    if item in prices:
        return f"The price of {item} is ₹{prices[item]}."
    return f"Sorry, {product_name} is not found in the catalog."

user_prompt = "How much does a keyboard cost?"

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=user_prompt,
    config=types.GenerateContentConfig(
        tools=[get_product_price],
    ),
)

print("User:", user_prompt)
print("AI Response:", response.text)
