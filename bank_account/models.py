from django.db import models


class BankAccount(models.Model):
    # --- Fields ---
    owner = models.CharField(max_length=100)          # owner ka naam, max 100 chars
    balance = models.DecimalField(             # decimal number for money
        max_digits=10,                               # max total digits = 10
        decimal_places=2,                               # decimal places = 2
        default=0                                # default value = 0
    )
    created_at = models.DateTimeField(auto_now_add=True)  # auto set when created

    # --- OOP Methods ---
    def deposit(self, amount):
        if amount <= 0:                  # amount 0 se zyada hona chahiye
            raise ValueError("Amount must be positive")
        self.balance += amount
        self.save()

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:                   # balance se zyada nahi nikal sakte
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.save()

    def __str__(self):
        return f"{self.owner} - Balance: ₹{self.balance}"  # "Arnav - Balance: ₹5000"

    class Meta:
        ordering = ['-created_at']                   # newest account pehle dikhaye