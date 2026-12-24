import os
from google import genai

# Create AI client
# client = genai.Client("GENAI_API_KEY")
# Connect to Gemini
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def get_loan_advice(loan_amount,interest_rate,monthly_emi):
    prompt = f"""
    You are an educational loan assistant.

    Explain this loan in simple language.

    Loan amount: ₹{loan_amount}
    Annual interest rate: {interest_rate}%
    Monthly EMI: ₹{monthly_emi}

    Please explain:
    1. What these loan details mean.
    2. What information is still needed to understand
       the full repayment picture.
    3. Three sensible questions the borrower should ask
       before making a repayment decision.

    Do not invent calculations or claim exact savings.
    Do not recommend a financial product.
    """
    # Send request to Gemini
    response = client.interactions.create(
    model="gemini-3.8-flash",
    input=prompt
    )

    return response.output_text

amount = input("Enter your loan amount: ")
interest_rate = input("Enter your interest rate: ")
monthly_emi = input("Enter your monthly emi: ")

advice = get_loan_advice(amount,interest_rate,monthly_emi)

print("\n--- AI LOAN ADVISOR ---")
print(advice)