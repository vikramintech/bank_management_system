import json
import random
import string
from pathlib import Path


class Bank:
    database = "/tmp/data.json"
    
    def __init__(self):
        if Path(self.database).exists():
            with open(self.database, "r") as f:
                self.data = json.load(f)
        else:
            self.data = []

    def save(self):
        with open(self.database, "w") as f:
            json.dump(self.data, f, indent=4)

    def generate_account(self):
        while True:
            acc = ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
            if not any(user["accountNo"] == acc for user in self.data):
                return acc

    def create_account(self, name, age, email, pin):

        if age < 18:
            return "Age must be above 18"

        if len(str(pin)) != 4:
            return "Pin must be 4 digits"

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "accountNo": self.generate_account(),
            "balance": 0
        }

        self.data.append(account)
        self.save()

        return account

    def authenticate(self, account, pin):
        for user in self.data:
            if user["accountNo"] == account and user["pin"] == pin:
                return user
        return None

    def deposit(self, account, pin, amount):

        user = self.authenticate(account, pin)

        if not user:
            return "Invalid credentials"

        if amount <= 0 or amount > 10000:
            return "Deposit must be between 1 and 10000"

        user["balance"] += amount
        self.save()

        return f"Deposited {amount}"

    def withdraw(self, account, pin, amount):

        user = self.authenticate(account, pin)

        if not user:
            return "Invalid credentials"

        if user["balance"] < amount:
            return "Insufficient balance"

        user["balance"] -= amount
        self.save()

        return f"Withdrawn {amount}"

    def get_details(self, account, pin):

        user = self.authenticate(account, pin)

        if not user:
            return None

        return user

    def delete(self, account, pin):

        user = self.authenticate(account, pin)

        if not user:
            return "Invalid account"

        self.data.remove(user)
        self.save()

        return "Account deleted"