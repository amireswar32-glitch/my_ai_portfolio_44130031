def calculate_average(numbers):
    if not numbers:
        raise ValueError("The list must contain at least one number.")

    total = sum(numbers)
    return total / len(numbers)


if __name__ == "__main__":
    print(calculate_average([10, 20, 30]))  # 20.0
