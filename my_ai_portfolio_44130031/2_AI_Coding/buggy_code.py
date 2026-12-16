# Intentionally buggy example for the AI coding exercise.
def calculate_average(numbers):
    total = 0
    for number in numbers:
        total += number
    return total / len(number)  # Bug: number is the last item, not the list length.

print(calculate_average([10, 20, 30]))
