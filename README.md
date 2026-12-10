# First Tool-Using AI

A simple Python script demonstrating AI function calling (tool use) by looking up product prices from a local JSON file.

## How the Tool-Use Loop Works

1. **User Prompt & Tool Definition:** The script sends the user's question (`"How much does a keyboard cost?"`) along with the `get_product_price` tool schema (function name, description, and parameters) to the AI model.
2. **Model Decides to Call Tool:** The AI realizes it does not know the price on its own, so instead of guessing, it pauses and requests a function call: `get_product_price(product_name="keyboard")`.
3. **Local Function Execution:** The Python script intercepts this request, runs `get_product_price("keyboard")`, reads `products.json`, and retrieves the result (`₹1500`).
4. **Result Returned to AI:** The script sends the function's output back to the AI model as tool context.
5. **Final Response Generation:** Using the retrieved price, the AI generates a natural language answer for the user (`"A keyboard costs ₹1500."`).

## Setup & Run

1. Install dependencies:
   ```bash
   pip install google-genai
