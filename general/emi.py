"""
emi=P*R(1+R)^N/(1+R)^N-1

P=loan amount
R=monthly interest rate(annual_rate/(12*100))
N=loan tenure in months

"""

loan_amount=int(input("Enter the loan amount: "))

interest_rate=int(input("Enter the annual interest rate: "))

loan_tenure=int(input("Enter the loan tenure in years: "))

p=loan_amount

r=interest_rate/(12*100)

n=loan_tenure*12

EMI=(p*r*(1+r)**n)/((1+r)**n-1)

print("The EMI is:", round(EMI,2))

total_payable_amount=EMI*n

print("The total payable amount is:", round(total_payable_amount,2))

total_interest=total_payable_amount-loan_amount

print("The total interest payable is:", round(total_interest,2))