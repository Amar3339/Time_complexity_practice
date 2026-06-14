class AgeError(Exception):
    pass

try:
    age = int(input("Enter age: "))

    if age < 18:
        raise AgeError("Not eligible")

    print("Allowed")

except AgeError as e:
    print("Error:", e)