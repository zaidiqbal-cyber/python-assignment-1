def get_stats(numbers):
    average = sum(numbers) / len(numbers)
    return min(numbers), max(numbers), average

result = get_stats([10, 20, 30, 40])
print(result)

minimum, maximum, average = result
print("Minimum:", minimum)
print("Maximum:", maximum)
print("Average:", average)