def is_disarium(n):
	"""Return True if n is a Disarium number.

	A Disarium number is a number in which the sum of its digits powered
	to their respective positions (starting at 1 from the left) equals
	the number itself. Example: 135 -> 1^1 + 3^2 + 5^3 = 135
	"""
	try:
		n_int = int(n)
	except Exception:
		raise ValueError("Input must be an integer")
	s = str(abs(n_int))
	total = sum(int(d) ** (i + 1) for i, d in enumerate(s))
	return total == n_int


def disarium_components(n):
	"""Return tuple (total, expression) for the Disarium computation.

	Example: for 135 returns (135, '1^1 + 3^2 + 5^3 = 135')
	"""
	n_int = int(n)
	s = str(abs(n_int))
	parts = [f"{d}^{i+1}" for i, d in enumerate(s)]
	total = sum(int(d) ** (i + 1) for i, d in enumerate(s))
	expr = " + ".join(parts) + f" = {total}"
	return total, expr


def main():
	import sys

	if len(sys.argv) > 1:
		for arg in sys.argv[1:]:
			try:
				n = int(arg)
			except ValueError:
				print(f"Skipping invalid input: {arg}")
				continue
			total, expr = disarium_components(n)
			status = "Disarium" if total == n else "Not Disarium"
			print(f"You entered: {n} -> {status} ({expr})")
	else:
		try:
			n = int(input('Enter a number: '))
		except Exception:
			print('Invalid input')
			return
		total, expr = disarium_components(n)
		print(f"You entered: {n} -> {'Disarium' if total == n else 'Not Disarium'} ({expr})")


if __name__ == '__main__':
	main()

