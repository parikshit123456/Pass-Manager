import json
import random
import string
from tkinter import *
from tkinter import messagebox
from tkinter import PhotoImage
import sys, os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)


DB_FILE = "data.json"
BG = "#E3F0A9"


# ================= UTILITY ================= #

def load_db():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        messagebox.showerror("Error", "Database file corrupted!")
        return {}


def save_db(data):
    try:
        with open(DB_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save: {e}")


def generate_password(length=8):
    chars = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(chars) for _ in range(length))


# ================= MAIN APP ================= #

class PasswordManager:

    def __init__(self, root):
        self.root = root
        self.root.title("Password Manager")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        # Logo
        try:
            self.logo = PhotoImage(file=resource_path("logo.png"))
            Label(root, image=self.logo, bg=BG).pack(pady=5)

        except:
            Label(root, text="Password Manager", font=("Arial", 14, "bold")).pack(pady=5)

        # Frame
        frame = Frame(root)
        frame.configure(bg=BG)
        frame.pack(pady=10)

        Label(frame, text="Website:", font=("Arial", 11), bg=BG).grid(row=0, column=0, sticky="w")
        self.website_entry = Entry(frame, width=28, font=("Arial", 11))
        self.website_entry.grid(row=0, column=1, pady=5)

        Label(frame, text="Username:", font=("Arial", 11), bg=BG).grid(row=1, column=0, sticky="w")
        self.username_entry = Entry(frame, width=28, font=("Arial", 11))
        self.username_entry.grid(row=1, column=1, pady=5)
        self.username_entry.insert(0, "parikshitbca@gmail.com")

        Label(frame, text="Password:", font=("Arial", 11), bg=BG).grid(row=2, column=0, sticky="w")
        self.password_entry = Entry(frame, width=28, font=("Arial", 11))
        self.password_entry.grid(row=2, column=1, pady=5)

        Button(frame, text="Search", command=self.search_pw,
        bg="#28a745", fg="white", activebackground="#218838", activeforeground="white"
        ).grid(row=0, column=2, padx=5, sticky="we")

        Button(frame, text="Generate", command=self.generate_pw,
        bg="#fd7e14", fg="white", activebackground="#e2630c", activeforeground="white"
        ).grid(row=2, column=2, padx=5, sticky="we")


        save_btn = Button(frame, text="Save", command=self.save_pw,
                  bg="#1CE6DB", fg="white",
                  activebackground="#169C96", activeforeground="white")
        save_btn.grid(row=3, column=0, columnspan=3, pady=12, sticky="we")
 

    def generate_pw(self):
        pw = generate_password()
        self.password_entry.delete(0, END)
        self.password_entry.insert(0, pw)

    def save_pw(self):
        website = self.website_entry.get().strip()
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        if not website or not username or not password:
            messagebox.showwarning("Warning", "All fields required!")
            return

        db = load_db()
        db[website] = {"username": username, "password": password}
        save_db(db)

        messagebox.showinfo("Success", "Password saved!")
        self.website_entry.delete(0, END)
        self.password_entry.delete(0, END)

    def search_pw(self):
        website = self.website_entry.get().strip()

        if not website:
            messagebox.showwarning("Warning", "Enter a website to search!")
            return

        db = load_db()
        if website not in db:
            messagebox.showinfo("Not Found", f"No entry found for '{website}'")
            return

        username = db[website]["username"]
        password = db[website]["password"]

        # popup window
        popup = Toplevel(self.root)
        popup.title("Password Info")
        popup.geometry("350x150")
        popup.resizable(False, False)

        Label(popup, text=f"Website: {website}", font=("Arial", 11)).pack(pady=5)
        Label(popup, text=f"Username: {username}", font=("Arial", 11)).pack(pady=2)
        Label(popup, text=f"Password: {password}", font=("Arial", 11, "bold")).pack(pady=2)

        Button(popup, text="Copy Password", command=lambda: self.copy_to_clipboard(password)).pack(pady=5)

    def copy_to_clipboard(self, pw):
        self.root.clipboard_clear()
        self.root.clipboard_append(pw)
        messagebox.showinfo("Copied!", "Password copied to clipboard!")


if __name__ == "__main__":
    root = Tk()
    PasswordManager(root)
    root.mainloop()