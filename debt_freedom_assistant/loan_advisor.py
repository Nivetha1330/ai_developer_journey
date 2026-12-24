import os
from google import genai

# # Create AI client
# # client = genai.Client("GENAI_API_KEY")
# # Connect to Gemini
# client = genai.Client(
#     api_key=os.getenv("GEMINI_API_KEY")
# )

def get_loan_advice(client, loan_amount, interest_rate, monthly_emi):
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


def get_positive_number(question):
    while True:
        try:
            value = float(input(question))
            if value <= 0:
                print("Please enter a number greater than zero.")
                continue
            return value
        except ValueError as e:
            print("Invalid input! Please enter a valid number.", e)

def create_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY environment variable is not set.")
    return genai.Client(api_key=api_key)

def collect_loan_details():
    loan_amount = get_positive_number("Enter your loan amount: ")
    interest_rate = get_positive_number("Enter your interest rate (in %): ")
    monthly_emi = get_positive_number("Enter your monthly EMI: ")
    return loan_amount, interest_rate, monthly_emi

def main():
    print("Welcome to the AI Loan Advisor!")
    try:
        client = create_gemini_client()
        loan_amount,interest_rate,monthly_emi = collect_loan_details()
        advice = get_loan_advice(client,loan_amount,interest_rate,monthly_emi)
        print("\n--- AI LOAN ADVISOR ---")
        print(advice if advice else "No response received.")

    except Exception as e:
        print(f"Application error: {e}")

if __name__ == "__main__":
    main()
