import tkinter as tk
from tkinter import messagebox

# Dictionary to store accounts {account_name: balance}
accounts = {}

# --- Functions ---
def add_account():
    name = entry_name.get()
    if name in accounts:
        messagebox.showwarning("Warning", "Account already exists!")
    elif name == "":
        messagebox.showwarning("Warning", "Please enter account name!")
    else:
        accounts[name] = 0.0
        messagebox.showinfo("Success", f"Account '{name}' created successfully!")
    entry_name.delete(0, tk.END)

def deposit_money():
    name = entry_name.get()
    try:
        amount = float(entry_amount.get())
        if name in accounts:
            accounts[name] += amount
            messagebox.showinfo("Success", f"₹{amount} deposited in '{name}'.")
        else:
            messagebox.showerror("Error", "Account not found!")
    except ValueError:
        messagebox.showerror("Error", "Enter valid amount!")

def withdraw_money():
    name = entry_name.get()
    try:
        amount = float(entry_amount.get())
        if name in accounts:
            if accounts[name] >= amount:
                accounts[name] -= amount
                messagebox.showinfo("Success", f"₹{amount} withdrawn from '{name}'.")
            else:
                messagebox.showerror("Error", "Insufficient balance!")
        else:
            messagebox.showerror("Error", "Account not found!")
    except ValueError:
        messagebox.showerror("Error", "Enter valid amount!")

def check_balance():
    name = entry_name.get()
    if name in accounts:
        balance = accounts[name]
        messagebox.showinfo("Balance", f"Account '{name}' balance: ₹{balance}")
    else:
        messagebox.showerror("Error", "Account not found!")

def exit_app():
    root.destroy()

# --- GUI Window ---
root = tk.Tk()
root.title("Smart Bank Account System")
root.geometry("400x350")
root.config(bg="lightblue")

# --- Labels and Entries ---
tk.Label(root, text="SMART BANK SYSTEM", font=("Arial", 16, "bold"), bg="white", fg="black").pack(pady=10)

tk.Label(root, text="Account Name:", bg="white").pack()
entry_name = tk.Entry(root, width=25)
entry_name.pack(pady=5)

tk.Label(root, text="Amount (₹):", bg="white").pack()
entry_amount = tk.Entry(root, width=25)
entry_amount.pack(pady=5)

# --- Buttons ---
tk.Button(root, text="Add Account", width=20, bg="green", fg="black", command=add_account).pack(pady=5)
tk.Button(root, text="Deposit Money", width=20, bg="skyblue", fg="black", command=deposit_money).pack(pady=5)
tk.Button(root, text="Withdraw Money", width=20, bg="orange", fg="black", command=withdraw_money).pack(pady=5)
tk.Button(root, text="Check Balance", width=20, bg="yellow", fg="black", command=check_balance).pack(pady=5)
tk.Button(root, text="Exit", width=20, bg="red", fg="black", command=exit_app).pack(pady=10)

root.mainloop()
