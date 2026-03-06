import tkinter as tk
from tkinter import ttk, messagebox
import ttkbootstrap as tb
from database import DatabaseManager

class StudentApp:
    def __init__(self, root):
        self.root = root
        self.db = DatabaseManager()

        self.root.title("Student Record Management System")
        self.root.geometry("1500x750")
        self.bg = "#F4F6F9"
        self.root.configure(bg=self.bg)

        self._init_variables()
        self._build_gui()
        self.display_data()

    # ---------- VARIABLES ----------
    def _init_variables(self):
        self.stdId = tk.StringVar()
        self.fName = tk.StringVar()
        self.lName = tk.StringVar()
        self.dob = tk.StringVar()
        self.age = tk.StringVar()
        self.gender = tk.StringVar()
        self.address = tk.StringVar()
        self.mobile = tk.StringVar()

    # ---------- GUI ----------
    def _build_gui(self):
        tb.Label(
            self.root, text="STUDENT RECORD MANAGEMENT SYSTEM",
            font=("Segoe UI", 26, "bold"),
            foreground="#2C3E50", background=self.bg
        ).pack(pady=10)

        self._left_panel()
        self._right_panel()
        self._buttons()

    def _left_panel(self):
        frame = tb.Frame(self.root, padding=20)
        frame.place(x=20, y=80, width=450, height=580)

        tb.Label(frame, text="Student Information",
                 font=("Segoe UI", 20, "bold")).grid(row=0, columnspan=2, pady=10)

        fields = [
            ("Student ID", self.stdId),
            ("First Name", self.fName),
            ("Last Name", self.lName),
            ("Date of Birth", self.dob),
            ("Age", self.age),
            ("Gender", self.gender),
            ("Address", self.address),
            ("Mobile No", self.mobile)
        ]

        for i, (text, var) in enumerate(fields, start=1):
            tb.Label(frame, text=text, font=("Segoe UI", 14)).grid(row=i, column=0, sticky="w", pady=5)
            tb.Entry(frame, textvariable=var, bootstyle="info").grid(row=i, column=1, pady=5)

        frame.grid_columnconfigure(1, weight=1)

    def _right_panel(self):
        frame = tb.Frame(self.root, padding=10)
        frame.place(x=490, y=80, width=980, height=580)

        tb.Label(frame, text="Student Records",
                 font=("Segoe UI", 20, "bold")).pack(pady=10)

        columns = ("ID", "StdId", "First", "Last", "DOB", "Age", "Gender", "Address", "Mobile")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", height=22)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center", width=120)

        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

    def _buttons(self):
        frame = tb.Frame(self.root, padding=10)
        frame.place(x=20, y=670, width=1460)

        buttons = [
            ("Add New", self.add_data, "success"),
            ("Display", self.display_data, "primary"),
            ("Clear", self.clear_data, "warning"),
            ("Delete", self.delete_data, "danger"),
            ("Update", self.update_data, "secondary"),
            ("Exit", self.root.destroy, "danger")
        ]

        for text, cmd, style in buttons:
            tb.Button(frame, text=text, command=cmd,
                      bootstyle=style, width=15).pack(side="left", padx=10)

    # ---------- LOGIC ----------
    def add_data(self):
        if not self.stdId.get() or not self.fName.get():
            messagebox.showerror("Error", "Student ID and First Name required")
            return
        self.db.insert(
            self.stdId.get(), self.fName.get(), self.lName.get(),
            self.dob.get(), self.age.get(), self.gender.get(),
            self.address.get(), self.mobile.get()
        )
        self.display_data()
        self.clear_data()
        messagebox.showinfo("Success", "Record Added Successfully")

    def display_data(self):
        self.tree.delete(*self.tree.get_children())
        for row in self.db.fetch_all():
            self.tree.insert("", tk.END, values=row)

    def delete_data(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a record")
            return
        record_id = self.tree.item(selected)["values"][0]
        self.db.delete(record_id)
        self.display_data()
        self.clear_data()

    def update_data(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select a record")
            return
        record_id = self.tree.item(selected)["values"][0]
        self.db.update(
            record_id, self.stdId.get(), self.fName.get(), self.lName.get(),
            self.dob.get(), self.age.get(), self.gender.get(),
            self.address.get(), self.mobile.get()
        )
        self.display_data()
        self.clear_data()

    def clear_data(self):
        for var in (self.stdId, self.fName, self.lName,
                    self.dob, self.age, self.gender,
                    self.address, self.mobile):
            var.set("")

    def on_select(self, event):
        try:
            values = self.tree.item(self.tree.selection()[0])["values"]
            self.stdId.set(values[1])
            self.fName.set(values[2])
            self.lName.set(values[3])
            self.dob.set(values[4])
            self.age.set(values[5])
            self.gender.set(values[6])
            self.address.set(values[7])
            self.mobile.set(values[8])
        except IndexError:
            pass


# ================= RUN APP =================
if __name__ == "__main__":
    root = tb.Window(themename="cosmo")
    app = StudentApp(root)
    root.mainloop() 
