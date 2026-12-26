codes = {"PK": "Pakistan", "SA": "Saudi Arabia", "AE": "UAE"}

swapped = {}
for code, country in codes.items():
    swapped[country] = code

print(swapped)