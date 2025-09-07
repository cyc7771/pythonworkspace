class BankAccount:
	def __init__(self, balance):
		self.balance = balance

	def deposit(self, amount):
		self.balance += amount
		print(f"Deposited: {amount}. New balance: {self.balance}")

	def withdraw(self, amount):
		self.balance -= amount
		print(f"Withdrew: {amount}. New balance: {self.balance}")

	def check_balance(self):
		print(f"Balance: {self.balance}")

if __name__ == "__main__":
	account = BankAccount(1000)
	account.deposit(500)
	account.withdraw(200)
	account.check_balance()
