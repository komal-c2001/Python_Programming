class AgeError(Exception):
    pass
try:
    age = 15
    if age < 18:
        raise AgeError("Age must be 18 or above")
    print("Eligible")
except AgeError as e:
    print(e)