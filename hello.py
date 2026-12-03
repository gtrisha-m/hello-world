password = input("Enter a password: ")

has_number = False
for ch in password:
    if ch.isdigit():
        has_number = True

if len(password) < 8:
    print("Weak: too short")
elif not has_number:
    print("Medium: add a number")
else:
    print("Strong!")