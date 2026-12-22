import tkinter as tk
from tkinter import messagebox
from datetime import datetime

accounts = {
    "1001": {
        "name": "Jyothi",
        "pin": "1234",
        "balance": 5000.0,
        "history": ["Account Opened: Rs. 5000.00"]
    },
    "1002": {
        "name": "Latha",
        "pin": "4321",
        "balance": 8000.0,
        "history": ["Account Opened: Rs. 8000.00"]
    },
    "1003": {
        "name": "Shilpa",
        "pin": "1111",
        "balance": 3000.0,
        "history": ["Account Opened: Rs. 3000.00"]
    }
}

# # Variables for current session
current_acc = None
pin_attempts = 0
max_attempts = 3

# # Entry widget references (set when screens are drawn)
acc_entry = None
pin_entry = None
deposit_entry = None
withdraw_entry = None
to_acc_entry = None
transfer_amt_entry = None
old_pin_entry = None
new_pin_entry = None
confirm_pin_entry = None


def clear_screen():
    for clean in container.winfo_children():
        clean.destroy()


def get_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M")


# # ---------------- 1. LOGIN SCREEN ----------------
def show_login_screen():
    global current_acc, acc_entry, pin_entry
    clear_screen()
    current_acc = None

    header = tk.Frame(container, bg="#0F172A", pady=20)
    header.pack(fill="x")

    tk.Label(
        header,
        text="WELCOME TO SIMPLE ATM",
        font=("Arial", 20, "bold"),
        bg="#0F172A",
        fg="#F8FAFC"
    ).pack()

    tk.Label(
        header,
        text="Please enter your Account Number and PIN",
        font=("Arial", 11),
        bg="#0F172A",
        fg="#94A3B8"
    ).pack(pady=5)

    form_frame = tk.LabelFrame(
        container,
        text="Login Details",
        font=("Arial", 12, "bold"),
        bg="#1E293B",
        fg="#F8FAFC",
        padx=30,
        pady=30
    )
    form_frame.pack(pady=40)

    tk.Label(
        form_frame,
        text="Account Number:",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=0, column=0, padx=10, pady=12, sticky="w")

    acc_entry = tk.Entry(form_frame, font=("Arial", 12), width=20)
    acc_entry.grid(row=0, column=1, padx=10, pady=12)

    tk.Label(
        form_frame,
        text="4-Digit PIN:",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=1, column=0, padx=10, pady=12, sticky="w")

    pin_entry = tk.Entry(form_frame, font=("Arial", 12), width=20, show="*")
    pin_entry.grid(row=1, column=1, padx=10, pady=12)

    login_btn = tk.Button(
        form_frame,
        text="LOGIN",
        font=("Arial", 12, "bold"),
        bg="#10B981",
        fg="white",
        width=18,
        pady=6,
        command=check_login
    )
    login_btn.grid(row=2, column=0, columnspan=2, pady=20)

    info_label = tk.Label(
        container,
        text="Demo Accounts:\n1001 (PIN: 1234)  |  1002 (PIN: 4321)  |  1003 (PIN: 1111)",
        font=("Arial", 10),
        bg="#1E293B",
        fg="#CBD5E1"
    )
    info_label.pack(pady=10)

    pin_entry.bind("<Return>", lambda event: check_login())


def check_login():
    global current_acc, pin_attempts
    acc_no = acc_entry.get().strip()
    pin = pin_entry.get().strip()

    if acc_no == "" or pin == "":
        messagebox.showwarning("Empty Field", "Please enter both Account Number and PIN.")
        return

    if acc_no not in accounts:
        messagebox.showerror("Error", "Account Number not found.")
        return

    if accounts[acc_no]["pin"] == pin:
        current_acc = acc_no
        pin_attempts = 0
        show_main_menu()
    else:
        pin_attempts += 1
        left = max_attempts - pin_attempts
        if left > 0:
            messagebox.showerror("Wrong PIN", f"Incorrect PIN! Attempts left: {left}")
        else:
            messagebox.showerror("Blocked", "Too many wrong attempts! Exiting ATM.")
            root.destroy()


# ---------------- 2. MAIN MENU SCREEN ----------------
def show_main_menu():
    clear_screen()
    user_name = accounts[current_acc]["name"]

    header = tk.Frame(container, bg="#0F172A", pady=18)
    header.pack(fill="x")

    tk.Label(
        header,
        text=f"Hello, {user_name}!",
        font=("Arial", 18, "bold"),
        bg="#0F172A",
        fg="#F8FAFC"
    ).pack()

    tk.Label(
        header,
        text=f"Account No: {current_acc}",
        font=("Arial", 11),
        bg="#0F172A",
        fg="#94A3B8"
    ).pack(pady=3)

    menu_frame = tk.Frame(container, bg="#1E293B", pady=25)
    menu_frame.pack()

    buttons = [
        ("Deposit Money", "#3B82F6", show_deposit_screen),
        ("Withdraw Money", "#EF4444", show_withdraw_screen),
        ("Balance Enquiry", "#10B981", show_balance_screen),
        ("Money Transfer", "#8B5CF6", show_transfer_screen),
        ("Mini Statement", "#F59E0B", show_statement_screen),
        ("Change PIN", "#06B6D4", show_pin_change_screen)
    ]

    row_num = 0
    col_num = 0
    for text, color, action in buttons:
        btn = tk.Button(
            menu_frame,
            text=text,
            font=("Arial", 12, "bold"),
            bg=color,
            fg="white",
            width=20,
            height=2,
            command=action
        )
        btn.grid(row=row_num, column=col_num, padx=15, pady=15)

        col_num += 1
        if col_num == 2:
            col_num = 0
            row_num += 1

    logout_btn = tk.Button(
        container,
        text="LOGOUT",
        font=("Arial", 12, "bold"),
        bg="#64748B",
        fg="white",
        width=20,
        pady=6,
        command=show_login_screen
    )
    logout_btn.pack(pady=20)


# ---------------- 3. DEPOSIT SCREEN ----------------
def show_deposit_screen():
    global deposit_entry
    clear_screen()

    tk.Label(
        container,
        text="DEPOSIT MONEY",
        font=("Arial", 18, "bold"),
        bg="#1E293B",
        fg="#F8FAFC"
    ).pack(pady=30)

    box = tk.Frame(container, bg="#1E293B")
    box.pack(pady=20)

    tk.Label(
        box,
        text="Enter Deposit Amount (Rs.):",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=0, column=0, padx=10, pady=10)

    deposit_entry = tk.Entry(box, font=("Arial", 12), width=20)
    deposit_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Button(
        container,
        text="Deposit Now",
        font=("Arial", 12, "bold"),
        bg="#10B981",
        fg="white",
        width=18,
        pady=6,
        command=do_deposit
    ).pack(pady=15)

    tk.Button(
        container,
        text="Back to Menu",
        font=("Arial", 11),
        bg="#64748B",
        fg="white",
        width=18,
        command=show_main_menu
    ).pack(pady=5)


def do_deposit():
    text = deposit_entry.get().strip()
    try:
        amount = float(text)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    if amount <= 0:
        messagebox.showwarning("Invalid", "Amount must be more than 0.")
        return

    accounts[current_acc]["balance"] += amount
    record = f"[{get_time()}] Deposit: +Rs. {amount:.2f}"
    accounts[current_acc]["history"].append(record)

    new_bal = accounts[current_acc]["balance"]
    messagebox.showinfo("Success", f"Deposited Rs. {amount:.2f}\nNew Balance: Rs. {new_bal:.2f}")
    show_main_menu()


# ---------------- 4. WITHDRAW SCREEN ----------------
def show_withdraw_screen():
    global withdraw_entry
    clear_screen()

    tk.Label(
        container,
        text="WITHDRAW MONEY",
        font=("Arial", 18, "bold"),
        bg="#1E293B",
        fg="#F8FAFC"
    ).pack(pady=30)

    box = tk.Frame(container, bg="#1E293B")
    box.pack(pady=20)

    tk.Label(
        box,
        text="Enter Withdraw Amount (Rs.):",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=0, column=0, padx=10, pady=10)

    withdraw_entry = tk.Entry(box, font=("Arial", 12), width=20)
    withdraw_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Button(
        container,
        text="Withdraw Now",
        font=("Arial", 12, "bold"),
        bg="#EF4444",
        fg="white",
        width=18,
        pady=6,
        command=do_withdraw
    ).pack(pady=15)

    tk.Button(
        container,
        text="Back to Menu",
        font=("Arial", 11),
        bg="#64748B",
        fg="white",
        width=18,
        command=show_main_menu
    ).pack(pady=5)


def do_withdraw():
    text = withdraw_entry.get().strip()
    try:
        amount = float(text)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return

    if amount <= 0:
        messagebox.showwarning("Invalid", "Amount must be more than 0.")
        return

    current_bal = accounts[current_acc]["balance"]
    if amount > current_bal:
        messagebox.showerror("No Balance", "You do not have enough money in your account.")
        return

    accounts[current_acc]["balance"] -= amount
    record = f"[{get_time()}] Withdraw: -Rs. {amount:.2f}"
    accounts[current_acc]["history"].append(record)

    new_bal = accounts[current_acc]["balance"]
    messagebox.showinfo("Success", f"Withdrawn Rs. {amount:.2f}\nNew Balance: Rs. {new_bal:.2f}")
    show_main_menu()


# ---------------- 5. BALANCE ENQUIRY SCREEN ----------------
def show_balance_screen():
    clear_screen()

    user = accounts[current_acc]
    bal = user["balance"]

    tk.Label(
        container,
        text="BALANCE ENQUIRY",
        font=("Arial", 18, "bold"),
        bg="#1E293B",
        fg="#F8FAFC"
    ).pack(pady=35)

    card = tk.LabelFrame(
        container,
        text="Account Summary",
        font=("Arial", 12, "bold"),
        bg="#0F172A",
        fg="#94A3B8",
        padx=40,
        pady=30
    )
    card.pack(pady=10)

    tk.Label(
        card,
        text=f"Name: {user['name']}",
        font=("Arial", 13),
        bg="#0F172A",
        fg="#F8FAFC"
    ).pack(pady=5)

    tk.Label(
        card,
        text=f"Account No: {current_acc}",
        font=("Arial", 13),
        bg="#0F172A",
        fg="#F8FAFC"
    ).pack(pady=5)

    tk.Label(
        card,
        text=f"Available Balance:\nRs. {bal:.2f}",
        font=("Arial", 20, "bold"),
        bg="#0F172A",
        fg="#10B981"
    ).pack(pady=15)

    tk.Button(
        container,
        text="Back to Menu",
        font=("Arial", 12, "bold"),
        bg="#64748B",
        fg="white",
        width=18,
        pady=6,
        command=show_main_menu
    ).pack(pady=30)


# ---------------- 6. MONEY TRANSFER SCREEN ----------------
def show_transfer_screen():
    global to_acc_entry, transfer_amt_entry
    clear_screen()

    tk.Label(
        container,
        text="MONEY TRANSFER",
        font=("Arial", 18, "bold"),
        bg="#1E293B",
        fg="#F8FAFC"
    ).pack(pady=30)

    box = tk.Frame(container, bg="#1E293B")
    box.pack(pady=15)

    tk.Label(
        box,
        text="Receiver Account No:",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=0, column=0, padx=10, pady=12, sticky="w")

    to_acc_entry = tk.Entry(box, font=("Arial", 12), width=20)
    to_acc_entry.grid(row=0, column=1, padx=10, pady=12)

    tk.Label(
        box,
        text="Transfer Amount (Rs.):",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=1, column=0, padx=10, pady=12, sticky="w")

    transfer_amt_entry = tk.Entry(box, font=("Arial", 12), width=20)
    transfer_amt_entry.grid(row=1, column=1, padx=10, pady=12)

    tk.Button(
        container,
        text="Transfer Money",
        font=("Arial", 12, "bold"),
        bg="#8B5CF6",
        fg="white",
        width=18,
        pady=6,
        command=do_transfer
    ).pack(pady=15)

    tk.Button(
        container,
        text="Back to Menu",
        font=("Arial", 11),
        bg="#64748B",
        fg="white",
        width=18,
        command=show_main_menu
    ).pack(pady=5)


def do_transfer():
    to_acc = to_acc_entry.get().strip()
    amt_text = transfer_amt_entry.get().strip()

    if to_acc == "" or amt_text == "":
        messagebox.showwarning("Empty", "Please fill all boxes.")
        return

    if to_acc == current_acc:
        messagebox.showerror("Error", "You cannot send money to your own account.")
        return

    if to_acc not in accounts:
        messagebox.showerror("Error", "Receiver account number not found.")
        return

    try:
        amount = float(amt_text)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for amount.")
        return

    if amount <= 0:
        messagebox.showwarning("Invalid", "Amount must be more than 0.")
        return

    if amount > accounts[current_acc]["balance"]:
        messagebox.showerror("No Balance", "You do not have enough balance.")
        return

    accounts[current_acc]["balance"] -= amount
    accounts[to_acc]["balance"] += amount

    time_now = get_time()
    accounts[current_acc]["history"].append(
        f"[{time_now}] Sent to {to_acc}: -Rs. {amount:.2f}"
    )
    accounts[to_acc]["history"].append(
        f"[{time_now}] Got from {current_acc}: +Rs. {amount:.2f}"
    )

    new_bal = accounts[current_acc]["balance"]
    messagebox.showinfo(
        "Success",
        f"Sent Rs. {amount:.2f} to {accounts[to_acc]['name']} ({to_acc}).\nNew Balance: Rs. {new_bal:.2f}"
    )
    show_main_menu()


# ---------------- 7. MINI STATEMENT SCREEN ----------------
def show_statement_screen():
    clear_screen()

    tk.Label(
        container,
        text="MINI STATEMENT",
        font=("Arial", 18, "bold"),
        bg="#1E293B",
        fg="#F8FAFC"
    ).pack(pady=20)

    history_box = tk.Listbox(
        container,
        font=("Courier", 10),
        width=60,
        height=15,
        bg="#0F172A",
        fg="#E2E8F0"
    )
    history_box.pack(pady=10)

    records = accounts[current_acc]["history"]
    last_records = records[-10:]

    if len(last_records) == 0:
        history_box.insert(tk.END, "No transactions yet.")
    else:
        for item in last_records:
            history_box.insert(tk.END, item)

    bal = accounts[current_acc]["balance"]
    tk.Label(
        container,
        text=f"Current Balance: Rs. {bal:.2f}",
        font=("Arial", 12, "bold"),
        bg="#1E293B",
        fg="#10B981"
    ).pack(pady=10)

    tk.Button(
        container,
        text="Back to Menu",
        font=("Arial", 11, "bold"),
        bg="#64748B",
        fg="white",
        width=18,
        pady=5,
        command=show_main_menu
    ).pack(pady=10)


# ---------------- 8. PIN CHANGE SCREEN ----------------
def show_pin_change_screen():
    global old_pin_entry, new_pin_entry, confirm_pin_entry
    clear_screen()

    tk.Label(
        container,
        text="CHANGE PIN",
        font=("Arial", 18, "bold"),
        bg="#1E293B",
        fg="#F8FAFC"
    ).pack(pady=30)

    box = tk.Frame(container, bg="#1E293B")
    box.pack(pady=15)

    tk.Label(
        box,
        text="Old PIN:",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=0, column=0, padx=10, pady=10, sticky="w")

    old_pin_entry = tk.Entry(box, font=("Arial", 12), width=20, show="*")
    old_pin_entry.grid(row=0, column=1, padx=10, pady=10)

    tk.Label(
        box,
        text="New 4-Digit PIN:",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=1, column=0, padx=10, pady=10, sticky="w")

    new_pin_entry = tk.Entry(box, font=("Arial", 12), width=20, show="*")
    new_pin_entry.grid(row=1, column=1, padx=10, pady=10)

    tk.Label(
        box,
        text="Confirm New PIN:",
        font=("Arial", 12),
        bg="#1E293B",
        fg="#F8FAFC"
    ).grid(row=2, column=0, padx=10, pady=10, sticky="w")

    confirm_pin_entry = tk.Entry(box, font=("Arial", 12), width=20, show="*")
    confirm_pin_entry.grid(row=2, column=1, padx=10, pady=10)

    tk.Button(
        container,
        text="Update PIN",
        font=("Arial", 12, "bold"),
        bg="#06B6D4",
        fg="white",
        width=18,
        pady=6,
        command=do_pin_change
    ).pack(pady=15)

    tk.Button(
        container,
        text="Back to Menu",
        font=("Arial", 11),
        bg="#64748B",
        fg="white",
        width=18,
        command=show_main_menu
    ).pack(pady=5)


def do_pin_change():
    old_pin = old_pin_entry.get().strip()
    new_pin = new_pin_entry.get().strip()
    confirm_pin = confirm_pin_entry.get().strip()

    if old_pin != accounts[current_acc]["pin"]:
        messagebox.showerror("Error", "Old PIN is wrong.")
        return

    if not new_pin.isdigit() or len(new_pin) != 4:
        messagebox.showwarning("Invalid PIN", "New PIN must be 4 digits only.")
        return

    if new_pin != confirm_pin:
        messagebox.showerror("Mismatch", "New PIN and Confirm PIN do not match.")
        return

    accounts[current_acc]["pin"] = new_pin
    accounts[current_acc]["history"].append(f"[{get_time()}] PIN Changed")
    messagebox.showinfo("Success", "Your PIN is changed successfully!")
    show_main_menu()


# Start the program
root = tk.Tk()
root.title("Simple ATM Machine")
root.geometry("1920x1080")
root.configure(bg="#1E293B")
root.resizable(True, True)

container = tk.Frame(root, bg="#1E293B")
container.pack()

show_login_screen()
root.mainloop()