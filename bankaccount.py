class BankAccount:
	def __init__(self, owner, balance):
		self.owner = owner
		self.__balance = balance

	def deposit(self, amount):
		self.__balance += amount
		print(f"Deposited {amount}. Current balance: {self.__balance}")

	def withdraw(self, amount):
		if amount > self.__balance:
			print("Insufficient balance.")
		else:
			self.__balance -= amount
			print(f"Withdrew {amount}. Current balance: {self.__balance}")

	def check_balance(self):
		print(f"Balance: {self.__balance}")

if __name__ == "__main__":
	account = BankAccount("John", 1000)
	account.deposit(200)
	account.withdraw(500)
	account.check_balance()
