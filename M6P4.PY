principal = float(input("Enter principal amount: "))
years = int(input("Enter years to maturity: "))

if principal > 100000 and years == 5:
    rate = 0.06
elif principal >= 50000 and principal <= 100000 and years == 10:
    rate = 0.05
elif principal >= 50000 and principal <=100000 and years == 5:
    rate = 0.04
else:
    rate = 0.02

interest = principal * rate

print(f"{'Principal':<20}${principal:>9.2f}")
print(f"{'Interest Rate':<20}{rate:>9.2%}")
print(f"{'Interest Amount':<20}${interest:>9.2f}")
