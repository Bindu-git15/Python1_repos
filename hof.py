#1. Add Country Code to Phone Numbers
phones = ["9876543210", "9123456780", "9988776655"]
result = list(map(lambda x: "+91-" + x, phones))
print(result)
# Convert Prices from Dollars to Rupees
prices = [10, 25, 40, 100]
result = list(map(lambda x: x * 83, prices))
print(result)
#3. Filter Gmail IDs
emails = ["harish@gmail.com", "abc@yahoo.com", "xyz@gmail.com"]
result = list(filter(lambda x: "@gmail.com" in x, emails))
print(result)
#4. Get Short Product Names
products = ["Pen", "Notebook", "Laptop", "Charger", "Bag"]
result = list(filter(lambda x: len(x) <= 5, products))
print(result)
#5. Convert Names to Usernames
names = ["Harish", "Sushma", "Nandu"]
result = list(map(lambda x: x.lower() + "@gmail.com", names))
print(result)
#6. Filter Expired Products
expiry_years = [2022, 2023, 2025, 2026]
result = list(filter(lambda x: x < 2025, expiry_years))
print(result)
#7. Mask Credit Card Numbers
cards = ["1234567890123456", "9876543210987654"]
result = list(map(lambda x: "*" * 12 + x[-4:], cards))
print(result)
#8. Filter High Salary Employees
salaries = [25000, 45000, 60000, 15000, 80000]
result = list(filter(lambda x: x >= 40000, salaries))
print(result)
#9. Format Product Labels
fruits = ["apple", "mango", "orange"]
result = list(map(lambda x: "Product: " + x.capitalize(), fruits))
print(result)
#10. Students Passed
marks = [35, 80, 55, 20, 90]
result = list(filter(lambda x: x >= 40, marks))
print(result)
#11. Filter Strong Passwords
passwords = ["abc123", "Admin@123", "hello", "Pa$$word"]
result = list(filter(lambda x: len(x) >= 8 and ("@" in x or "$" in x), passwords))
print(result)
#12. Process Transaction Records
transactions = ["1000-CREDIT", "500-DEBIT", "1200-CREDIT", "200-DEBIT"]

# Extract amounts as integers
amounts = list(map(lambda x: int(x.split("-")[0]), transactions))

# Filter credits and debits
credits = list(filter(lambda x: "CREDIT" in x, transactions))
debits = list(filter(lambda x: "DEBIT" in x, transactions))

print("Amounts:", amounts)
print("Credits:", credits)
print("Debits:", debits)

