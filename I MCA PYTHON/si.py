# Simple Interest Calculator (minimal)
P = float(input("Principal (P): "))
R = float(input("Annual Interest Rate (%) (R): "))
T = float(input("Time in years (T): "))

simple_interest = (P * R * T) / 100
total_amount = P + simple_interest

print(f"Simple Interest: {simple_interest}")
print(f"Total Amount: {total_amount}")