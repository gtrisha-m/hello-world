password = input("Enter a password: ")

has_number = False
has_upper = False
has_symbol = False

for ch in password:
    if ch.isdigit():
        has_number = True
    elif ch.isupper():
        has_upper = True
    elif not ch.isalnum():
        has_symbol = True

score = 0
if len(password) >= 8:
    score += 1
if has_number:
    score += 1
if has_upper:
    score += 1
if has_symbol:
    score += 1

if score <= 1:
    print("Weak")
elif score <= 3:
    print("Medium")
else:
    print("Strong!")