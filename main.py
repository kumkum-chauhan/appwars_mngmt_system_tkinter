import tkinter as tk
from tkinter import ttk, messagebox
from database import init_db, add_employee, fetch_employees, update_employee, delete_employee, search_employee
import datetime

class AppwareManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Appware Management System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="#f0f0f0")

        # Variables
        self.emp_id_var = tk.StringVar()
        self.emp_name_var = tk.StringVar()
        self.emp_number_var = tk.StringVar()
        self.emp_designation_var = tk.StringVar()
        self.joining_date_var = tk.StringVar()
        self.emp_sal_var = tk.StringVar()
        
        self.search_by = tk.StringVar()
        self.search_txt = tk.StringVar()

        # Title
        title = tk.Label(self.root, text="Appware Management System", font=("Helvetica", 30, "bold"), bg="#2c3e50", fg="white", bd=10, relief=tk.GROOVE)
        title.pack(side=tk.TOP, fill=tk.X)

        # Manage Frame
        manage_frame = tk.Frame(self.root, bd=4, relief=tk.RIDGE, bg="#ecf0f1")
        manage_frame.place(x=20, y=100, width=450, height=580)

        m_title = tk.Label(manage_frame, text="Manage Employees", font=("Helvetica", 20, "bold"), bg="#ecf0f1", fg="#2c3e50")
        m_title.grid(row=0, columnspan=2, pady=20)

        lbl_id = tk.Label(manage_frame, text="Emp ID", font=("Helvetica", 12, "bold"), bg="#ecf0f1")
        lbl_id.grid(row=1, column=0, pady=10, padx=20, sticky="w")
        txt_id = tk.Entry(manage_frame, textvariable=self.emp_id_var, font=("Helvetica", 12), bd=2, relief=tk.GROOVE)
        txt_id.grid(row=1, column=1, pady=10, padx=20, sticky="w")

        lbl_name = tk.Label(manage_frame, text="Emp Name", font=("Helvetica", 12, "bold"), bg="#ecf0f1")
        lbl_name.grid(row=2, column=0, pady=10, padx=20, sticky="w")
        txt_name = tk.Entry(manage_frame, textvariable=self.emp_name_var, font=("Helvetica", 12), bd=2, relief=tk.GROOVE)
        txt_name.grid(row=2, column=1, pady=10, padx=20, sticky="w")

        lbl_num = tk.Label(manage_frame, text="Emp Number", font=("Helvetica", 12, "bold"), bg="#ecf0f1")
        lbl_num.grid(row=3, column=0, pady=10, padx=20, sticky="w")
        txt_num = tk.Entry(manage_frame, textvariable=self.emp_number_var, font=("Helvetica", 12), bd=2, relief=tk.GROOVE)
        txt_num.grid(row=3, column=1, pady=10, padx=20, sticky="w")

        lbl_des = tk.Label(manage_frame, text="Designation", font=("Helvetica", 12, "bold"), bg="#ecf0f1")
        lbl_des.grid(row=4, column=0, pady=10, padx=20, sticky="w")
        txt_des = tk.Entry(manage_frame, textvariable=self.emp_designation_var, font=("Helvetica", 12), bd=2, relief=tk.GROOVE)
        txt_des.grid(row=4, column=1, pady=10, padx=20, sticky="w")

        lbl_date = tk.Label(manage_frame, text="Joining Date", font=("Helvetica", 12, "bold"), bg="#ecf0f1")
        lbl_date.grid(row=5, column=0, pady=10, padx=20, sticky="w")
        txt_date = tk.Entry(manage_frame, textvariable=self.joining_date_var, font=("Helvetica", 12), bd=2, relief=tk.GROOVE)
        txt_date.grid(row=5, column=1, pady=10, padx=20, sticky="w")
        self.joining_date_var.set(datetime.date.today().strftime("%Y-%m-%d"))

        lbl_sal = tk.Label(manage_frame, text="Salary", font=("Helvetica", 12, "bold"), bg="#ecf0f1")
        lbl_sal.grid(row=6, column=0, pady=10, padx=20, sticky="w")
        txt_sal = tk.Entry(manage_frame, textvariable=self.emp_sal_var, font=("Helvetica", 12), bd=2, relief=tk.GROOVE)
        txt_sal.grid(row=6, column=1, pady=10, padx=20, sticky="w")

        # Button Frame
        btn_frame = tk.Frame(manage_frame, bd=4, relief=tk.RIDGE, bg="#ecf0f1")
        btn_frame.place(x=15, y=480, width=410)

        add_btn = tk.Button(btn_frame, text="Add", width=8, command=self.add_employee_data, bg="#27ae60", fg="white", font=("Helvetica", 10, "bold")).grid(row=0, column=0, padx=10, pady=10)
        update_btn = tk.Button(btn_frame, text="Update", width=8, command=self.update_employee_data, bg="#2980b9", fg="white", font=("Helvetica", 10, "bold")).grid(row=0, column=1, padx=10, pady=10)
        delete_btn = tk.Button(btn_frame, text="Delete", width=8, command=self.delete_employee_data, bg="#c0392b", fg="white", font=("Helvetica", 10, "bold")).grid(row=0, column=2, padx=10, pady=10)
        clear_btn = tk.Button(btn_frame, text="Clear", width=8, command=self.clear_fields, bg="#7f8c8d", fg="white", font=("Helvetica", 10, "bold")).grid(row=0, column=3, padx=10, pady=10)

        # Details Frame
        details_frame = tk.Frame(self.root, bd=4, relief=tk.RIDGE, bg="#ecf0f1")
        details_frame.place(x=500, y=100, width=820, height=580)

        lbl_search = tk.Label(details_frame, text="Search By", font=("Helvetica", 12, "bold"), bg="#ecf0f1")
        lbl_search.grid(row=0, column=0, pady=10, padx=20, sticky="w")

        combo_search = ttk.Combobox(details_frame, textvariable=self.search_by, font=("Helvetica", 12), state="readonly", width=10)
        combo_search['values'] = ("emp_id", "emp_name", "emp_number")
        combo_search.grid(row=0, column=1, padx=20, pady=10)
        combo_search.current(0)

        txt_search = tk.Entry(details_frame, textvariable=self.search_txt, font=("Helvetica", 12), bd=2, relief=tk.GROOVE)
        txt_search.grid(row=0, column=2, pady=10, padx=20, sticky="w")

        search_btn = tk.Button(details_frame, text="Search", width=10, command=self.search_data, bg="#f39c12", fg="white", font=("Helvetica", 10, "bold")).grid(row=0, column=3, padx=10, pady=10)
        show_all_btn = tk.Button(details_frame, text="Show All", width=10, command=self.fetch_data, bg="#8e44ad", fg="white", font=("Helvetica", 10, "bold")).grid(row=0, column=4, padx=10, pady=10)

        # Table Frame
        table_frame = tk.Frame(details_frame, bd=4, relief=tk.RIDGE, bg="#ecf0f1")
        table_frame.place(x=10, y=70, width=790, height=480)

        scroll_x = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        self.employee_table = ttk.Treeview(table_frame, columns=("id", "name", "number", "designation", "date", "salary"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.employee_table.xview)
        scroll_y.config(command=self.employee_table.yview)

        self.employee_table.heading("id", text="Emp ID")
        self.employee_table.heading("name", text="Name")
        self.employee_table.heading("number", text="Number")
        self.employee_table.heading("designation", text="Designation")
        self.employee_table.heading("date", text="Joining Date")
        self.employee_table.heading("salary", text="Salary")
        
        self.employee_table['show'] = 'headings'
        self.employee_table.column("id", width=100)
        self.employee_table.column("name", width=150)
        self.employee_table.column("number", width=120)
        self.employee_table.column("designation", width=150)
        self.employee_table.column("date", width=100)
        self.employee_table.column("salary", width=100)
        
        self.employee_table.pack(fill=tk.BOTH, expand=1)
        self.employee_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    def add_employee_data(self):
        if self.emp_id_var.get() == "" or self.emp_name_var.get() == "" or self.emp_number_var.get() == "":
            messagebox.showerror("Error", "Required fields (ID, Name, Number) are missing!")
        elif not self.emp_number_var.get().isdigit():
            messagebox.showerror("Error", "Employee Number must be numeric!")
        elif not self.emp_sal_var.get().replace('.', '', 1).isdigit() and self.emp_sal_var.get() != "":
            messagebox.showerror("Error", "Salary must be a valid number!")
        else:
            success, msg = add_employee(
                self.emp_id_var.get(),
                self.emp_name_var.get(),
                self.emp_number_var.get(),
                self.emp_designation_var.get(),
                self.joining_date_var.get(),
                self.emp_sal_var.get()
            )
            if success:
                messagebox.showinfo("Success", msg)
                self.fetch_data()
                self.clear_fields()
            else:
                messagebox.showerror("Error", msg)

    def fetch_data(self):
        rows = fetch_employees()
        if len(rows) != 0:
            self.employee_table.delete(*self.employee_table.get_children())
            for row in rows:
                self.employee_table.insert('', tk.END, values=row)

    def clear_fields(self):
        self.emp_id_var.set("")
        self.emp_name_var.set("")
        self.emp_number_var.set("")
        self.emp_designation_var.set("")
        self.joining_date_var.set(datetime.date.today().strftime("%Y-%m-%d"))
        self.emp_sal_var.set("")

    def get_cursor(self, ev):
        cursor_row = self.employee_table.focus()
        contents = self.employee_table.item(cursor_row)
        row = contents['values']
        if row:
            self.emp_id_var.set(row[0])
            self.emp_name_var.set(row[1])
            self.emp_number_var.set(row[2])
            self.emp_designation_var.set(row[3])
            self.joining_date_var.set(row[4])
            self.emp_sal_var.set(row[5])

    def update_employee_data(self):
        if self.emp_id_var.get() == "":
            messagebox.showerror("Error", "Select an employee to update!")
        else:
            success, msg = update_employee(
                self.emp_id_var.get(),
                self.emp_name_var.get(),
                self.emp_number_var.get(),
                self.emp_designation_var.get(),
                self.joining_date_var.get(),
                self.emp_sal_var.get()
            )
            if success:
                messagebox.showinfo("Success", msg)
                self.fetch_data()
                self.clear_fields()

    def delete_employee_data(self):
        if self.emp_id_var.get() == "":
            messagebox.showerror("Error", "Select an employee to delete!")
        else:
            success, msg = delete_employee(self.emp_id_var.get())
            if success:
                messagebox.showinfo("Success", msg)
                self.fetch_data()
                self.clear_fields()

    def search_data(self):
        if self.search_by.get() == "" or self.search_txt.get() == "":
            messagebox.showerror("Error", "Select search criteria and enter text!")
        else:
            rows = search_employee(self.search_by.get(), self.search_txt.get())
            if len(rows) != 0:
                self.employee_table.delete(*self.employee_table.get_children())
                for row in rows:
                    self.employee_table.insert('', tk.END, values=row)
            else:
                self.employee_table.delete(*self.employee_table.get_children())
                messagebox.showinfo("Info", "No records found!")

if __name__ == "__main__":
    init_db()
    root = tk.Tk()
    obj = AppwareManagementSystem(root)
    root.mainloop()
