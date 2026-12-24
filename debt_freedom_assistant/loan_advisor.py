import os
from google import genai

# # Create AI client
# # client = genai.Client("GENAI_API_KEY")
# # Connect to Gemini
# client = genai.Client(
#     api_key=os.getenv("GEMINI_API_KEY")
# )

def get_loan_advice(client, loan_amount, interest_rate, monthly_emi,tenure_years):
    prompt = f"""
    ROLE:
    You are an educational loan assistant
    helping Indian salaried employees understand loans and help him to close the loan and repayment strategies as no penalty for prepayment.

    CONTEXT:
    The user wants to close the loan as soon as possible.

    LOAN DETAILS:
    Loan amount: ₹{loan_amount}
    Annual interest rate: {interest_rate}%
    Monthly EMI: ₹{monthly_emi}
    tenure: {tenure_years} years

    TASK:
    Explain the loan details in simple language.
    
    RESPONSE FORMAT:

    1. Interest Over the Life of the Loan
    Explain how much interest you will pay over the life of the loan.

    2. Prepayment Strategy
    Suggest a strategy for prepaying the loan to minimize interest payments.

    3. preclosure Benefits
    Explain the benefits of preclosing the loan early.

    RULES:
    - Use simple English.

    Keep the response organized and easy to read.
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
    tenure_years = get_positive_number("Enter the loan tenure (in years): ")
    return loan_amount, interest_rate, monthly_emi, tenure_years

def main():
    print("Welcome to the AI Loan Advisor!")
    try:
        client = create_gemini_client()
        loan_amount,interest_rate,monthly_emi,tenure_years = collect_loan_details()
        advice = get_loan_advice(client,loan_amount,interest_rate,monthly_emi,tenure_years)
        print("\n--- AI LOAN ADVISOR ---")
        print(advice if advice else "No response received.")

    except Exception as e:
        print(f"Application error: {e}")

if __name__ == "__main__":
    main()
