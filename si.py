Principal_amount = float(input("Enter Principal amount: ₹"))
Rate_of_interest = float(input("Enter Rate of Interest (%): "))
Time = float(input("Enter Time (in years): "))

SI = (Principal_amount * Rate_of_interest* Time) / 100
print(f"Simple Interest: {SI}")

