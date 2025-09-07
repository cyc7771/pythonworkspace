class CurrencyConverter:
	def __init__(self):
		self.usd_rate = 0.033
		self.eur_rate = 0.031

	def convert_to_usd(self, amount):
		return amount * self.usd_rate

	def convert_to_eur(self, amount):
		return amount * self.eur_rate

if __name__ == "__main__":
	converter = CurrencyConverter()
	print(f"100 units to USD: {converter.convert_to_usd(100):.1f}")
	print(f"100 units to EUR: {converter.convert_to_eur(100):.1f}")
