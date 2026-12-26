#Given person = {"name": "Ali", "age": 22} , print the value of email using get() so the program shows Not available instead of crashing.
person = {"name": "Ali", "age": 22}

print(person.get("email", "Not available"))