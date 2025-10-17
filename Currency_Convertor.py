from datetime import datetime

# Static exchange rates relative to 1 INR
rates = {
    "INR": 1,
    "USD": 0.012,
    "EUR": 0.011,
    "GBP": 0.0098,
    "JPY": 1.62,
    "AUD": 0.018
}

# Function to convert currency
def convert_currency(amount, from_currency, to_currency):
    if from_currency in rates and to_currency in rates:
        converted = amount * (rates[to_currency] / rates[from_currency])
        return round(converted, 2)
    else:
        print("⚠️ Invalid currency code!")
        return None

# Save conversion to history
def save_to_history(text):
    with open("history.txt", "a") as file:
        file.write(f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')} - {text}\n")

# Quick conversions menu
def quick_convert(option):
    if option == '1':
        amount = float(input("Enter amount in INR: "))
        result = convert_currency(amount, 'INR', 'USD')
        text = f"{amount} INR = {result} USD"
        print(f"💱 {text}")
        save_to_history(text)
    elif option == '2':
        amount = float(input("Enter amount in USD: "))
        result = convert_currency(amount, 'USD', 'INR')
        text = f"{amount} USD = {result} INR"
        print(f"💱 {text}")
        save_to_history(text)
    elif option == '3':
        amount = float(input("Enter amount in USD: "))
        result = convert_currency(amount, 'USD', 'EUR')
        text = f"{amount} USD = {result} EUR"
        print(f"💱 {text}")
        save_to_history(text)
    elif option == '4':
        amount = float(input("Enter amount in EUR: "))
        result = convert_currency(amount, 'EUR', 'USD')
        text = f"{amount} EUR = {result} USD"
        print(f"💱 {text}")
        save_to_history(text)
    elif option == '5':
        custom_conversion()
    elif option == '6':
        view_history()
    elif option == '7':
        print("👋 Thank you for using the Currency Converter. Goodbye!")
        exit()
    else:
        print("⚠️ Invalid option! Please select a number between 1–7.")

# Custom conversion
def custom_conversion():
    amount = float(input("Enter amount: "))
    from_currency = input("From currency (e.g., INR, USD, EUR): ").upper()
    to_currency = input("To currency (e.g., USD, INR, GBP): ").upper()
    result = convert_currency(amount, from_currency, to_currency)
    if result is not None:
        text = f"{amount} {from_currency} = {result} {to_currency}"
        print(f"💱 {text}")
        save_to_history(text)

# View conversion history
def view_history():
    print("\n📜 Conversion History:")
    try:
        with open("history.txt", "r") as file:
            lines = file.readlines()
            if not lines:
                print("No history found.")
            else:
                for line in lines:
                    print(line.strip())
    except FileNotFoundError:
        print("No history file found yet.")

# Main program loop
while True:
    print("\n🌍 WELCOME TO THE OFFLINE PYTHON CURRENCY CONVERTER 🌍")
    print("-----------------------------------------------------")
    print("1️⃣  INR → USD")
    print("2️⃣  USD → INR")
    print("3️⃣  USD → EUR")
    print("4️⃣  EUR → USD")
    print("5️⃣  Custom Conversion")
    print("6️⃣  View Conversion History")
    print("7️⃣  Exit")
    print("-----------------------------------------------------")
    choice = input("Select an option (1–7): ")
    quick_convert(choice)
