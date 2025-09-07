class Student:
	def __init__(self, name, age, score):
		self.name = name
		self.age = age
		self.score = score

	def show_info(self):
		print(f"Name: {self.name}, Age: {self.age}, Score: {self.score}")

if __name__ == "__main__":
	student = Student("John", 20, 85)
	student.show_info()
