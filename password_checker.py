import tkinter as tk

def check():
    password = entry.get()
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1

    if score <= 1:
        result.config(text="Weak")
    elif score <= 3:
        result.config(text="Medium")
    else:
        result.config(text="Strong!")

window = tk.Tk()
window.title("Password Checker")
window.geometry("300x160")

tk.Label(window, text="Enter a password:").pack(pady=8)
entry = tk.Entry(window, width=30)
entry.pack()
tk.Button(window, text="Check", command=check).pack(pady=8)
result = tk.Label(window, text="")
result.pack()

window.mainloop()