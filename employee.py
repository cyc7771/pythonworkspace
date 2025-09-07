class Employee:
	def __init__(self, name, salary):
		self.name = name
		self.salary = salary

	def apply_bonus(self, percent):
		self.salary += self.salary * (percent / 100)

	def show_info(self):
		print(f"Employee: {self.name}, Salary: {self.salary}")

if __name__ == "__main__":
	employee = Employee("Alice", 50000)
	employee.apply_bonus(10)
	employee.show_info()
