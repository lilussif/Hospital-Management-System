from datetime import date
import mysql.connector
import random
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import StringVar


class HospitalApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hospital Management System")
        self.resizable(False, False)
        self.configure(bg="#72a6bb")

        # Constants for styling and dimensions (now part of the class for consistency)
        self.WINDOW_WIDTH = 1200
        self.WINDOW_HEIGHT = 700
        self.BG_COLOR = "#72a6bb"
        self.WHITE = "white"
        self.FONT_HEADING = ("Helvetica", 20, "bold")
        self.FONT_TEXT = ("Helvetica", 12)

        # Admin account (moved into the class)
        self.admin = {
            "username": "admin",
            "password": "admin"
        }

        # --- Set Consistent Window Size and Center on Screen ---
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (self.WINDOW_WIDTH // 2)
        y = (screen_height // 2) - (self.WINDOW_HEIGHT // 2)
        self.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}+{x}+{y}")
        # --- End Centering ---

        # FIX: Initialize StringVars *before* creating frames that use them
        self.username_login = tk.StringVar()
        self.password_login = tk.StringVar()

        # Container to hold all frames, allowing them to be stacked
        self.container = tk.Frame(self)
        self.container.pack(side="top", fill="both", expand=True)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        self.create_welcome_login_frames()
        self.create_main_app_frames()

        self.show_frame("Welcome") # Start with the Welcome frame

    def create_welcome_login_frames(self):
        # Welcome Frame
        welcome_frame = tk.Frame(self.container, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        self.frames["Welcome"] = welcome_frame
        welcome_frame.grid(row=0, column=0, sticky="nsew")
        self.setup_welcome_frame(welcome_frame)

        # Login Frame
        login_frame = tk.Frame(self.container, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        self.frames["Login"] = login_frame
        login_frame.grid(row=0, column=0, sticky="nsew")
        self.setup_login_frame(login_frame)

    def create_main_app_frames(self):
        # Dashboard Frame
        dashboard_frame = tk.Frame(self.container, bg="#72a6bb", width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        self.frames["Dashboard"] = dashboard_frame
        dashboard_frame.grid(row=0, column=0, sticky="nsew")
        self.setup_dashboard(dashboard_frame)

        # Patient Frame
        patient_frame_instance = tk.Frame(self.container, bg="#77a8b6", width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        self.frames["Patient"] = patient_frame_instance
        patient_frame_instance.grid(row=0, column=0, sticky="nsew")
        self.setup_patient_frame(patient_frame_instance)

        # Doctors Frame
        doctors_frame_instance = tk.Frame(self.container, bg="#77a8b6", width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        self.frames["Doctors"] = doctors_frame_instance
        doctors_frame_instance.grid(row=0, column=0, sticky="nsew")
        self.setup_doctors_frame(doctors_frame_instance)

        # Staff Frame
        staff_frame_instance = tk.Frame(self.container, bg="#77a8b6", width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        self.frames["Staff"] = staff_frame_instance
        staff_frame_instance.grid(row=0, column=0, sticky="nsew")
        self.setup_staff_frame(staff_frame_instance)

        # Statistics Frame
        statistics_frame_instance = tk.Frame(self.container, bg="#72a6bb", width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        self.frames["Statistics"] = statistics_frame_instance
        statistics_frame_instance.grid(row=0, column=0, sticky="nsew")
        self.setup_statistics_frame(statistics_frame_instance)


    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()

    # --- Welcome Page Content ---
    def setup_welcome_frame(self, welcome_frame):
        welcome_frame.configure(bg=self.BG_COLOR)

        welcome_content = tk.Frame(welcome_frame, bg=self.BG_COLOR)
        welcome_content.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(welcome_content, text="🏥", font=("Arial", 70), bg=self.BG_COLOR, fg=self.WHITE).pack(pady=10)
        tk.Label(welcome_content, text="Hospital Management System", font=self.FONT_HEADING, bg=self.BG_COLOR, fg=self.WHITE).pack(pady=10)
        tk.Label(welcome_content,
                 text="Streamline your healthcare operations with our\ncomprehensive management solution.\nSecure, efficient, and user-friendly.",
                 font=self.FONT_TEXT, bg=self.BG_COLOR, fg=self.WHITE, justify="center").pack(pady=10)

        tk.Button(welcome_content, text="Continue to Login", font=self.FONT_TEXT, bg=self.WHITE, fg=self.BG_COLOR, width=20,
                  command=lambda: self.show_frame("Login")).pack(pady=20) # Changed command

    # --- Login Page Content ---
    def setup_login_frame(self, login_frame):
        # Left Panel
        left_panel = tk.Frame(login_frame, width=self.WINDOW_WIDTH//2, bg=self.BG_COLOR)
        left_panel.pack(side='left', fill='both', expand=True)

        left_content = tk.Frame(left_panel, bg=self.BG_COLOR)
        left_content.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(left_content, text="🏥", font=("Arial", 40), bg=self.BG_COLOR, fg=self.WHITE).pack(pady=10)
        tk.Label(left_content, text="Hospital Management System", font=self.FONT_HEADING, bg=self.BG_COLOR, fg=self.WHITE).pack(pady=10)
        tk.Label(left_content,
                 text="Streamline your healthcare operations with our\ncomprehensive management solution.\nSecure, efficient, and user-friendly.",
                 font=self.FONT_TEXT, bg=self.BG_COLOR, fg=self.WHITE, justify="center").pack(pady=10)

        # Right Panel
        right_login = tk.Frame(login_frame, width=self.WINDOW_WIDTH//2, bg=self.WHITE)
        right_login.pack(side='right', fill='both', expand=True)

        login_content = tk.Frame(right_login, bg=self.WHITE)
        login_content.place(relx=0.5, rely=0.5, anchor='center')

        tk.Label(login_content, text="Welcome Back", font=self.FONT_HEADING, bg=self.WHITE).pack(pady=(0, 10))
        tk.Label(login_content, text="Please sign in to your account", font=self.FONT_TEXT, bg=self.WHITE).pack(pady=(0, 20))

        # Username field
        tk.Label(login_content, text="Username", font=self.FONT_TEXT, bg=self.WHITE).pack(anchor='w', padx=5)
        # Use self.username_login and self.password_login for StringVar
        self.username_entry = tk.Entry(login_content, font=self.FONT_TEXT, textvariable=self.username_login)
        self.username_entry.pack(pady=5, ipadx=50, ipady=5)

        # Password field
        tk.Label(login_content, text="Password", font=self.FONT_TEXT, bg=self.WHITE).pack(anchor='w', padx=5)
        self.password_entry = tk.Entry(login_content, font=self.FONT_TEXT, show="*", textvariable=self.password_login)
        self.password_entry.pack(pady=5, ipadx=50, ipady=5)

        # Login button
        button_frame_login = tk.Frame(login_content, bg=self.WHITE)
        button_frame_login.pack(pady=20)
        tk.Button(button_frame_login, text="OK", bg=self.BG_COLOR, fg=self.WHITE, font=self.FONT_TEXT, width=10,
                  command=self.login_check).pack() # Changed command
    
    
    # Function to check login credentials
    def login_check(self):
        username = self.username_login.get().strip() # Get from StringVar
        password = self.password_login.get().strip() # Get from StringVar

        if username == self.admin["username"] and password == self.admin["password"]:
            messagebox.showinfo("Login Success", f"Welcome, {username}!")
            self.show_frame("Dashboard") # Navigate to dashboard on success
            # Clear fields after successful login
            self.username_login.set("")
            self.password_login.set("")
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
            # Clear password field on failure for security
            self.password_login.set("")


    ## Dashboard Frame Setup
    def setup_dashboard(self, frame):
        # Title
        tk.Label(frame, text="Hospital Dashboard", font=("Arial", 30, "bold"), bg="#72a6bb", fg="white").pack(pady=50)

        # Button Style
        button_style = {
            "width": 15,
            "height": 3,
            "bg": "white",
            "fg": "#72a6bb",
            "font": ("Arial", 16, "bold")
        }

        # --- Centralize Buttons ---
        button_container = tk.Frame(frame, bg="#72a6bb")
        button_container.pack(expand=True, pady=(0, 50)) # Use pack to center the grid frame

        btn_patients = tk.Button(button_container, text="Patients", **button_style, command=lambda: self.show_frame("Patient"))
        btn_doctors = tk.Button(button_container, text="Doctors", **button_style, command=lambda: self.show_frame("Doctors"))
        btn_staff = tk.Button(button_container, text="Staff", **button_style, command=lambda: self.show_frame("Staff"))
        btn_status = tk.Button(button_container, text="Statistics", **button_style, command=lambda: self.show_frame("Statistics"))

        # Use grid to arrange buttons in a 2x2 layout
        btn_patients.grid(row=0, column=0, padx=50, pady=30, ipadx=20, ipady=10)
        btn_doctors.grid(row=0, column=1, padx=50, pady=30, ipadx=20, ipady=10)
        btn_staff.grid(row=1, column=0, padx=50, pady=30, ipadx=20, ipady=10)
        btn_status.grid(row=1, column=1, padx=50, pady=30, ipadx=20, ipady=10)
        # --- End Centralize Buttons ---

    ## Patient Frame Setup
    def setup_patient_frame(self, patient_frame):
        # Define internal frames (patient_frame, add_patient_frame)
        # Using a dictionary to manage internal frames for Patient
        patient_internal_frames = {}

        # These internal frames should occupy the full 1200x700 of the parent patient_frame
        patient_list_frame = tk.Frame(patient_frame, bg="#77a8b6", width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        patient_internal_frames["List"] = patient_list_frame
        patient_list_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        add_patient_details_frame = tk.Frame(patient_frame, bg="#72a6bb", width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT)
        patient_internal_frames["Add"] = add_patient_details_frame
        add_patient_details_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        def show_patient_internal_frame(frame_name):
            patient_internal_frames[frame_name].tkraise()

        # ========================== Patient List View (Main Patient Frame) ==========================
        main_frame = tk.Frame(patient_list_frame, bg="white", width=1100, height=530)
        main_frame.place(relx=0.5, rely=0.05, anchor="n")

        columns = ("name", "id", "department", "examination date")
        tree = ttk.Treeview(main_frame, columns=columns, show="headings", height=10)

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=200)
        
         # Back Button Deleting
        def clear_entries():
            entry1.delete(0, tk.END)
            entry2.delete(0, tk.END)
            entry3.delete(0, tk.END)  

    ## Tree styling
      # Data In Tree
        def connect_db():
            try:
                return mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",  
                    database="hospitail"
                )
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", str(err))
                return None
        def load_patients_into_treeview():
            conn = connect_db()
            if not conn:
                return

            try:
                cursor = conn.cursor()
                cursor.execute("SELECT name, id, department, date FROM patients")
                records = cursor.fetchall()

                # Clear any old data
                for row in tree.get_children():
                    tree.delete(row)

                #  Insert the new data
                for row in records:
                    tree.insert("", tk.END, values=row)

            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", str(err))
            finally:
                conn.close()
        # 1.Treeview
        tree = ttk.Treeview(main_frame, columns=("name", "id", "department", "exam_date"), show="headings")
        tree.heading("name", text="name")
        tree.heading("id", text="id")
        tree.heading("department", text="department")
        tree.heading("exam_date", text="examination date")

        # 2. style
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background="#e6e6e6", foreground="#333", anchor="center")
        style.configure("Treeview", font=("Segoe UI", 10), foreground="#72a6bb", background="white", rowheight=40, fieldbackground="white")
        style.map("Treeview", background=[("selected", "#cceeff")])

        # 3. Scrollbar
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

        # 4.Display the table
        tree.pack(expand=True, fill="both", padx=20, pady=20)

        # 5. Load data from the database
        load_patients_into_treeview()

        # Button Frame for Patient List View
        def rounded_button(master, text, command=None):
            return tk.Button(master, text=text, bg="white", fg="#77a8b6",
                            font=("Segoe UI", 10, "bold"), bd=0,
                            padx=45, pady=10,
                            relief="flat", highlightthickness=0, command=command)

        button_frame_patient_list = tk.Frame(patient_list_frame, bg="#77a8b6")
        button_frame_patient_list.place(relx=0.5, rely=0.92, anchor="center")
        refresh_btn = tk.Button(main_frame, text="🔄 Refresh", command=load_patients_into_treeview)
        refresh_btn.pack(pady=10)


        add_btn = rounded_button(button_frame_patient_list, "Add", command=lambda: show_patient_internal_frame("Add"))
        back_btn = rounded_button(button_frame_patient_list, "Back", command=lambda: self.show_frame("Dashboard"))

        add_btn.pack(side="left", padx=30)
        back_btn.pack(side="left", padx=30)
        
        # Add Patient Function
        from datetime import date
        def connect_db():
            import mysql.connector
            from tkinter import messagebox
            try:
                return mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root", 
                    database="hospitail"
                )
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Connection failed:\n{err}")
                return None
        

        def add_patient():
            name = entry1.get().strip()
            department = entry2.get().strip()
            exam_date = entry3.get().strip()

            if not name or not department or not exam_date:
                messagebox.showwarning("Missing Info", "Please fill in all fields.")
                return

            try:
                # Validate the date format
                from datetime import datetime
                datetime.strptime(exam_date, "%Y-%m-%d")

                conn = connect_db()
                if conn:
                    cursor = conn.cursor()

                    #  Check if the same patient already exists in the database
                    cursor.execute("""
                        SELECT * FROM patients
                        WHERE name=%s AND department=%s AND date=%s
                    """, (name, department, exam_date))
                    existing_patient = cursor.fetchone()

                    if existing_patient:
                        messagebox.showwarning("Duplicate Entry", "⚠️ This patient is already registered for this department and date.")
                        return

                    #  Generate a random ID
                    random_id = random.randint(1000, 9999)
                    cursor.execute("""
                        INSERT INTO patients (id, name, department, date)
                        VALUES (%s, %s, %s, %s)
                    """, (random_id, name, department, exam_date))
                    conn.commit()
                    messagebox.showinfo("Success", f"Patient added with ID: {random_id}")
            except mysql.connector.IntegrityError:
                messagebox.showerror("Error", f"❌ ID {random_id} already exists. Try again.")
            except ValueError:
                messagebox.showerror("Invalid Date", "Please enter date in YYYY-MM-DD format.")
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
            finally:
                if conn:
                    conn.close()
            entry1.delete(0, tk.END)
            entry2.delete(0, tk.END)
            entry3.delete(0, tk.END)




        # ========================== Add Patient Details Frame ==========================
        container_add_patient = tk.Frame(add_patient_details_frame, bg="white", padx=30, pady=30)
        container_add_patient.place(relx=0.5, rely=0.5, anchor="center", width=900, height=500)

        title_lbl = tk.Label(container_add_patient, text="ADD Patient", font=("arial", 22, "bold"), bg="white", fg="#00668F")
        title_lbl.place(relx=0.5, y=20, anchor="n")

        lbl1 = tk.Label(container_add_patient, text='Name', font=('arial', 16, "bold"), bg="white", fg="#72a6bb")
        lbl1.place(x=100, y=100)
        entry1 = tk.Entry(container_add_patient, font=('arial', 14), width=30, bd=1, relief="solid")
        entry1.place(x=300, y=100)

        lbl2 = tk.Label(container_add_patient, text='Department', font=('arial', 16, "bold"), bg="white", fg="#72a6bb")
        lbl2.place(x=100, y=160)
        entry2 = tk.Entry(container_add_patient, font=('arial', 14), width=30, bd=1, relief="solid")
        entry2.place(x=300, y=160)

        lbl3 = tk.Label(container_add_patient, text='Examination Date', font=('arial', 16, "bold"), bg="white", fg="#72a6bb")
        lbl3.place(x=100, y=220)
        entry3 = tk.Entry(container_add_patient, font=('arial', 14), width=30, bd=1, relief="solid")
        entry3.place(x=300, y=220)

        # Back & Add buttons for Add Patient Frame
        btn_back_add_patient = tk.Button(container_add_patient, text="Back", font=('arial', 14), bg="#ffffff", fg="#72a6bb",
                                    command=lambda:(clear_entries() ,show_patient_internal_frame("List")))
        btn_back_add_patient.place(x=200, y=350, width=150, height=40)

        btn_add_patient = tk.Button(container_add_patient, text="Add", font=('arial', 14), bg="#ffffff", fg="#72a6bb" ,  command=add_patient)
        btn_add_patient.place(x=500, y=350, width=150, height=40)
        
        # Start with the patient list view
        show_patient_internal_frame("List")
       
    ## Doctors Frame Setup
    def setup_doctors_frame(self, doctors_frame):
        # Define internal frames (main_frame, add_frame, remove_frame)
        doctors_internal_frames = {}

        # These internal frames should occupy the full 1200x700 of the parent doctors_frame
        doctors_list_frame = tk.Frame(doctors_frame, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT, bg="#77a8b6")
        doctors_internal_frames["List"] = doctors_list_frame
        doctors_list_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        add_doctor_frame = tk.Frame(doctors_frame, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT, bg="#72a6bb")
        doctors_internal_frames["Add"] = add_doctor_frame
        add_doctor_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        remove_doctor_frame = tk.Frame(doctors_frame, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT, bg="#72a6bb")
        doctors_internal_frames["Remove"] = remove_doctor_frame
        remove_doctor_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        def show_doctors_internal_frame(frame_name):
            doctors_internal_frames[frame_name].tkraise()

        # ====== Load Doctors ======
        def connect_db():
            try:
                return mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",
                    database="hospitail"
                )
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Connection failed:\n{err}")
                return None

        def load_Doctors_into_treeview():
           # Clear the table before reloading the data
            for item in tree.get_children():
                tree.delete(item)

            try:
                conn = connect_db()
                cursor = conn.cursor()
                cursor.execute("SELECT name ,id, speciality, salary FROM doctors")
                rows = cursor.fetchall()

                for row in rows:
                    tree.insert("", "end", values=row)
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                if conn:
                    conn.close()
        # Back Button Deleting
        def clear_entries():
            name_entry.delete(0, tk.END)
            speciality_entry.delete(0, tk.END)
            salary_entry.delete(0, tk.END)  
            id_entry.delete(0, tk.END)

        # ----------------- DOCTORS MAIN LIST FRAME -----------------
        white_box = tk.Frame(doctors_list_frame, bg="white", width=1050, height=580)
        white_box.place(relx=0.5, rely=0.05, anchor="n")

        columns = ("name", "id", "speciality", "salary")
        tree = ttk.Treeview(white_box, columns=columns, show="headings", height=10)

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=170)

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background="#e6e6e6", foreground="#333", anchor="center")
        style.configure("Treeview", font=("Segoe UI", 9), foreground="#72a6bb", background="white", rowheight=40)
        style.map("Treeview", background=[("selected", "#cceeff")])

        scrollbar = ttk.Scrollbar(white_box, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        tree.pack(expand=True, fill="both", padx=20, pady=20)

        def rounded_button(master, text, cmd):
            return tk.Button(master, text=text, bg="white", fg="#77a8b6",
                            font=("Segoe UI", 10, "bold"), bd=0, padx=25, pady=10,
                            relief="flat", command=cmd)

        button_frame_doctors_list = tk.Frame(doctors_list_frame, bg="#77a8b6")
        button_frame_doctors_list.place(relx=0.5, rely=0.92, anchor="center")

        add_btn = rounded_button(button_frame_doctors_list, "Add", lambda: show_doctors_internal_frame("Add"))
        remove_btn = rounded_button(button_frame_doctors_list, "Remove", lambda: show_doctors_internal_frame("Remove"))
        exit_btn = rounded_button(button_frame_doctors_list, "Back", lambda: self.show_frame("Dashboard"))

        add_btn.pack(side="left", padx=30)
        remove_btn.pack(side="left", padx=30)
        exit_btn.pack(side="left", padx=30)
        load_Doctors_into_treeview()

       # Add Doctor Function
        def connect_db():
            try:
                return mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",
                    database="hospitail"
                )
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Connection failed:\n{err}")
                return None

        def add_doctor():
            name = name_entry.get().strip()
            speciality = speciality_entry.get().strip()
            salary = salary_entry.get().strip()

            if not name or not speciality or not salary:
                messagebox.showwarning("Missing Info", "Please fill in all fields.")
                return

            try:
                salary_float = float(salary)

                conn = connect_db()
                if conn:
                    cursor = conn.cursor()

                  #  Validate only name + speciality

                    cursor.execute("""
                        SELECT * FROM doctors
                        WHERE name=%s AND speciality=%s
                    """, (name, speciality))
                    existing_doctor = cursor.fetchone()

                    if existing_doctor:
                        messagebox.showwarning("Duplicate Entry", "⚠️ This doctor already exists in the system.")
                        return

                  #  Generate a random ID
                    random_id = random.randint(1000, 9999)

                    cursor.execute("""
                        INSERT INTO doctors (id, name, speciality, salary)
                        VALUES (%s, %s, %s, %s)
                    """, (random_id, name, speciality, salary_float))
                    conn.commit()
                    messagebox.showinfo("Success", f"✅ Doctor added successfully with ID: {random_id}")

            except mysql.connector.IntegrityError:
                messagebox.showerror("Error", f"❌ ID {random_id} already exists. Try again.")
            except ValueError:
                messagebox.showerror("Invalid Salary", "Please enter a valid number.")
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
            finally:
                if conn:
                    conn.close()

            #  Clear input fields after adding
            name_entry.delete(0, tk.END)
            speciality_entry.delete(0, tk.END)
            salary_entry.delete(0, tk.END)



        # ----------------- ADD DOCTOR FRAME -----------------
        tk.Label(add_doctor_frame, text='ADD DOCTOR', font=('arial', 24, "bold"), bg="#72a6bb", fg="white").place(x=490, y=30)

        input_box = tk.Frame(add_doctor_frame, bg="white")
        input_box.place(x=310, y=100, width=580, height=400)

        label_font = ('arial', 16, "bold")
        entry_font = ('arial', 14)

        tk.Label(input_box, text='Name:', font=label_font, bg="white", fg="#72a6bb").place(x=80, y=70)
        tk.Label(input_box, text='Speciality:', font=label_font, bg="white", fg="#72a6bb").place(x=80, y=140)
        tk.Label(input_box, text='Salary:', font=label_font, bg="white", fg="#72a6bb").place(x=80, y=210)

        name_entry = tk.Entry(input_box, font=entry_font, width=20, bd=1, relief="solid")
        speciality_entry = tk.Entry(input_box, font=entry_font, width=20, bd=1, relief="solid")
        salary_entry = tk.Entry(input_box, font=entry_font, width=20, bd=1, relief="solid")

        name_entry.place(x=250, y=70)
        speciality_entry.place(x=250, y=140)
        salary_entry.place(x=250, y=210)

        tk.Button(add_doctor_frame, text="Back", font=('arial', 14), bg="#ffffff", fg="#72a6bb",
                command=lambda:(clear_entries(), show_doctors_internal_frame("List"))).place(x=350, y=560, width=150, height=35)
        tk.Button(add_doctor_frame, text="Add", font=('arial', 14), bg="#ffffff", fg="#72a6bb" , command=add_doctor).place(x=700, y=560, width=150, height=35)
        
      
        # ====== Remove Doctor Function ======
        def remove_doctor(doctor_id):
            if not doctor_id:
                messagebox.showwarning("Warning", "Please enter an ID.")
                return

            try:
                conn = connect_db()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM doctors WHERE id = %s", (doctor_id,))
                conn.commit()

                if cursor.rowcount > 0:
                    messagebox.showinfo("Success", f"Doctor with ID {doctor_id} removed successfully.")
                    load_Doctors_into_treeview() #  Refresh the table after deletion
                    id_entry.delete(0, tk.END)
                else:
                    messagebox.showwarning("Not Found", f"No doctor found with ID {doctor_id}.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                if conn:
                    conn.close()


      
        # ----------------- REMOVE DOCTOR FRAME -----------------
        remove_box = tk.Frame(remove_doctor_frame, bg="#72a6bb")
        remove_box.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(remove_box, text='Enter the ID to remove', font=('arial', 18, "bold"),
                bg="#72a6bb", fg="white").pack(pady=10)

        id_entry = tk.Entry(remove_box, font=('arial', 14), width=30, bd=1, relief="solid",
                            bg="#72a6bb", highlightbackground="#FFFFFF", highlightthickness=2, borderwidth=0)
        id_entry.pack(pady=20)

        btns_box = tk.Frame(remove_doctor_frame, bg="#72a6bb")
        btns_box.place(relx=0.5, rely=0.7, anchor="center")

        tk.Button(btns_box, text="Back", font=('arial', 14), bg="#ffffff", fg="#72a6bb",
                command=lambda:(clear_entries(), show_doctors_internal_frame("List"))).pack(side="left", padx=20, ipadx=10, ipady=2)
        tk.Button(btns_box, text="Remove", font=('arial', 14), bg="#ffffff", fg="#72a6bb" , command=lambda: remove_doctor(id_entry.get())).pack(side="left", padx=20, ipadx=10, ipady=2)
        refresh_btn = tk.Button(white_box, text="🔄 Refresh", command=load_Doctors_into_treeview)
        refresh_btn.pack(pady=10)
        

        show_doctors_internal_frame("List")

    ## Staff Frame Setup
    def setup_staff_frame(self, staff_frame):
        # Define internal frames (staff_frame, add_frame, remove_frame)
        staff_internal_frames = {}

        # These internal frames should occupy the full 1200x700 of the parent staff_frame
        staff_list_frame = tk.Frame(staff_frame, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT, bg="#77a8b6")
        staff_internal_frames["List"] = staff_list_frame
        staff_list_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        add_staff_frame = tk.Frame(staff_frame, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT, bg="#72a6bb")
        staff_internal_frames["Add"] = add_staff_frame
        add_staff_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        remove_staff_frame = tk.Frame(staff_frame, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT, bg="#72a6bb")
        staff_internal_frames["Remove"] = remove_staff_frame
        remove_staff_frame.place(x=0, y=0, width=self.WINDOW_WIDTH, height=self.WINDOW_HEIGHT) # Ensure full size

        def show_staff_internal_frame(frame_name):
            staff_internal_frames[frame_name].tkraise()
       
        # Back Button Deleting
        def clear_entries():
            entries["Name"].delete(0, tk.END)
            entries["Role"].delete(0, tk.END)
            gender_var.set(None)
            entries["Department"].delete(0, tk.END)
            entries["Phone"].delete(0, tk.END)
            entries["Hire Date"].delete(0, tk.END)
            remove_entry.delete(0, tk.END)



        # ==================== STAFF LIST FRAME ====================
        main_container = tk.Frame(staff_list_frame, bg="white", width=900, height=530)
        main_container.place(relx=0.5, rely=0.05, anchor="n")

        columns = ("name", "id", "role", "gender", "department", "phone", "hire date")
        tree = ttk.Treeview(main_container, columns=columns, show="headings", height=10)
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, anchor="center", width=130)

        scrollbar = ttk.Scrollbar(main_container, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        tree.pack(expand=True, fill="both", padx=20, pady=20)

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"), background="#e6e6e6", foreground="#333")
        style.configure("Treeview", font=("Segoe UI", 9), foreground="#72a6bb", background="white", rowheight=40)
        style.map("Treeview", background=[("selected", "#cceeff")])

        button_frame_staff_list = tk.Frame(staff_list_frame, bg="#77a8b6")
        button_frame_staff_list.place(relx=0.5, rely=0.92, anchor="center")

        def rounded_button(master, text, command=None):
            return tk.Button(master, text=text, bg="white", fg="#77a8b6",
                            font=("Segoe UI", 10, "bold"), bd=0, padx=25, pady=10,
                            relief="flat", highlightthickness=0, command=command)

        add_btn = rounded_button(button_frame_staff_list, "Add", lambda: show_staff_internal_frame("Add"))
        remove_btn = rounded_button(button_frame_staff_list, "Remove", lambda: show_staff_internal_frame("Remove"))
        exit_btn = rounded_button(button_frame_staff_list, "Back", lambda: self.show_frame("Dashboard"))

        add_btn.pack(side="left", padx=30)
        remove_btn.pack(side="left", padx=30)
        exit_btn.pack(side="left", padx=30)

        # ====== Load Stuff ======
        def connect_db():
            try:
                return mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",
                    database="hospitail"
                )
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Connection failed:\n{err}")
                return None 
            

        def load_Staff_into_treeview():
                try:
                    conn = connect_db()
                    if conn:
                        cursor = conn.cursor()
                        #  Fetch all staff data
                        cursor.execute("SELECT name, id, role, gender, department, phone, hire_date FROM staff")
                        rows = cursor.fetchall()

                        #  Clear the Treeview before reloading data
                        tree.delete(*tree.get_children())

                        #  Insert data into the Treeview
                        for row in rows:
                            tree.insert("", "end", values=row)

                except Exception as e:
                    messagebox.showerror("Database Error", str(e))
                finally:
                    if conn:
                        conn.close()

        # Add Stuff Function
        def connect_db():
            try:
                return mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",
                    database="hospitail"
                )
            except mysql.connector.Error as err:
                messagebox.showerror("Database Error", f"Connection failed:\n{err}")
                return None

        def add_staff(name, role, gender, department, phone, hire_date):
            if not name or not role or not gender or not department or not phone or not hire_date:
                messagebox.showwarning("Missing Info", "Please fill in all fields.")
                return
            #  Check if any field is empty
            if not phone.isdigit() or len(phone) != 11 or not phone.startswith("01"):
                messagebox.showerror("Invalid Phone", "Phone number must be 11 digits and start with '01'.")
                return
            if gender == "none":
                messagebox.showwarning("Missing Info", "Please select a gender.")
                return

            try:
                #  Ensure the date is in the correct format

                from datetime import datetime
                datetime.strptime(hire_date, "%Y-%m-%d")

                conn = connect_db()
                if conn:
                    cursor = conn.cursor()

                    #  Check if the data already exists
                    cursor.execute("""
                        SELECT * FROM staff 
                        WHERE name=%s AND role=%s AND gender=%s 
                        AND department=%s AND phone=%s AND hire_date=%s
                    """, (name, role, gender, department, phone, hire_date))
                    existing_data = cursor.fetchone()

                    if existing_data:
                        messagebox.showwarning("Duplicate Entry", "⚠️ This Employee already exists in the system.")
                        return

                    # Create a new random ID
                    random_id = random.randint(1000, 9999)

                    cursor.execute("""
                        INSERT INTO staff (id, name, role, gender, department, phone, hire_date)
                        VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """, (random_id, name, role, gender, department, phone, hire_date))
                    conn.commit()
                    messagebox.showinfo("Success", f"✅ Employee added successfully with ID: {random_id}")

            except mysql.connector.IntegrityError:
                messagebox.showerror("Error", f"❌ ID {random_id} already exists. Try again.")
            except ValueError:
                messagebox.showerror("Invalid Date", "Please enter date in YYYY-MM-DD format.")
            except Exception as e:
                messagebox.showerror("Database Error", str(e))
            finally:
                if conn:
                    conn.close()

            #  Clear input fields after adding
            entries["Name"].delete(0, tk.END)
            entries["Role"].delete(0, tk.END)
            gender_var.set(None)
            entries["Department"].delete(0, tk.END)
            entries["Phone"].delete(0, tk.END)
            entries["Hire Date"].delete(0, tk.END)


        # ==================== ADD STAFF FRAME ====================
        form = tk.Frame(add_staff_frame, bg="white")
        form.place(x=275, y=70, width=650, height=480)

        tk.Label(add_staff_frame, text='ADD STAFF', font=('arial', 22, "bold"), bg="#72a6bb", fg="#ffffff").place(x=520, y=20)

        fields = ["Name", "Role", "Gender", "Department", "Phone", "Hire Date"]
        entries = {}
        y_positions = [70, 130, 185, 240, 295, 350]

        for i, field in enumerate(fields):
            tk.Label(form, text=field, font=('arial', 16, "bold"), bg="white", fg="#72a6bb").place(x=80, y=y_positions[i])

        entries["Name"] = tk.Entry(form, font=('arial', 14), width=20, bd=1, relief="solid")
        entries["Name"].place(x=300, y=75)

        entries["Role"] = tk.Entry(form, font=('arial', 14), width=20, bd=1, relief="solid")
        entries["Role"].place(x=300, y=135)

        gender_var = tk.StringVar(value="none")
        tk.Radiobutton(form, text="Male", variable=gender_var, value="Male", font=('arial', 14),
                    bg="white", fg="#72a6bb").place(x=300, y=190)
        tk.Radiobutton(form, text="Female", variable=gender_var, value="Female", font=('arial', 14),
                    bg="white", fg="#72a6bb").place(x=420, y=190)

        entries["Department"] = tk.Entry(form, font=('arial', 14), width=20, bd=1, relief="solid")
        entries["Department"].place(x=300, y=245)

        entries["Phone"] = tk.Entry(form, font=('arial', 14), width=20, bd=1, relief="solid")
        entries["Phone"].place(x=300, y=300)

        entries["Hire Date"] = tk.Entry(form, font=('arial', 14), width=20, bd=1, relief="solid")
        entries["Hire Date"].place(x=300, y=355)

        tk.Button(add_staff_frame, text="Back", font=('arial', 14), bg="#ffffff", fg="#72a6bb",
                command=lambda:(clear_entries(), show_staff_internal_frame("List"))).place(x=300, y=600, width=150, height=30)
        tk.Button(add_staff_frame, text="Add", font=('arial', 14), bg="#ffffff", fg="#72a6bb",command=lambda: add_staff(
        entries["Name"].get(),
        entries["Role"].get(),
        gender_var.get(),
        entries["Department"].get(),
        entries["Phone"].get(),
        entries["Hire Date"].get())).place(x=750, y=600, width=150, height=30)
        load_Staff_into_treeview()
        
        # ====== Remove Staff Function ======
        def remove_staff(staff_id):
            if not staff_id:
                messagebox.showwarning("Warning", "Please enter an ID.")
                return

            try:
                conn = connect_db()
                cursor = conn.cursor()
                cursor.execute("DELETE FROM staff WHERE id = %s", (staff_id,))
                conn.commit()

                if cursor.rowcount > 0:
                    messagebox.showinfo("Success", f"Empioyee with ID {staff_id} removed successfully.")
                    load_Staff_into_treeview()  #  Refresh the table after deletion

                    remove_entry.delete(0, tk.END)
                else:
                    messagebox.showwarning("Not Found", f"No doctor found with ID {staff_id}.")
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                if conn:
                    conn.close()
        # ==================== REMOVE STAFF FRAME ====================
        remove_inner = tk.Frame(remove_staff_frame, bg="#72a6bb")
        remove_inner.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(remove_inner, text='Enter the ID to remove', font=('arial', 18, "bold"),
                bg="#72a6bb", fg="white").pack(pady=10)

        remove_entry = tk.Entry(remove_inner, font=('arial', 14), width=30, bd=1, relief="solid",
                                bg="#72a6bb", highlightbackground="#FFFFFF", highlightthickness=2, borderwidth=0)
        remove_entry.pack(pady=10, ipady=5)

        btns_frame = tk.Frame(remove_inner, bg="#72a6bb")
        btns_frame.pack(pady=20)

        tk.Button(btns_frame, text="Back", font=('arial', 14), bg="#ffffff", fg="#72a6bb",
                command=lambda:(clear_entries(), show_staff_internal_frame("List"))).pack(side="left", padx=20, ipadx=10, ipady=2)

        tk.Button(btns_frame, text="Remove", font=('arial', 14), bg="#ffffff", fg="#72a6bb" ,command=lambda: remove_staff(remove_entry.get())).pack(side="left", padx=20, ipadx=10, ipady=2)
        refresh_btn = tk.Button(main_container, text="🔄 Refresh",  command=load_Staff_into_treeview)
        refresh_btn.pack(pady=10)
        show_staff_internal_frame("List")

   ## Statistics Frame Setup
    def setup_statistics_frame(self, statistics_frame):
       
       
       # StringVar to dynamically update labels
       
        doctor_var = tk.StringVar()
        patient_var = tk.StringVar()
        staff_var = tk.StringVar()


        # Function to fetch counts from the database
        def get_counts():
            import mysql.connector
            try:
                # Connect to the database
                conn = mysql.connector.connect(
                    host="localhost",
                    user="root",
                    password="root",
                    database="hospitail"
                )
                cursor = conn.cursor()

                # Get total number of doctors
                cursor.execute("SELECT COUNT(*) FROM doctors")
                doctors_count = cursor.fetchone()[0]

                # Get total number of patients
                cursor.execute("SELECT COUNT(*) FROM patients")
                patients_count = cursor.fetchone()[0]

                # Get total number of staff
                cursor.execute("SELECT COUNT(*) FROM staff")
                staff_count = cursor.fetchone()[0]

                conn.close()
                return doctors_count, patients_count, staff_count

            except Exception as e:
                print("Database Error:", e)
                return 0, 0, 0  # Default values in case of error
        
        def refresh_data_auto():
            """Refresh data every 5 seconds automatically."""
            doctors, patients, staff = get_counts()
            doctor_var.set(doctors)
            patient_var.set(patients)
            staff_var.set(staff)
            statistics_frame.after(5000, refresh_data_auto)  # Refresh every 5 seconds

        # Function to refresh data
        def refresh_data():
            """Manual refresh when clicking the button."""
            doctors, patients, staff = get_counts()
            doctor_var.set(doctors)
            patient_var.set(patients)
            staff_var.set(staff)

        # Call refresh_data() once to load initial data
        refresh_data()


        
        # Fetch real data
        doctor_count, patient_count, staff_count = get_counts()

        # Main title
        tk.Label(statistics_frame, text="Hospital Statistics", font=("Arial", 30, "bold"), bg="#72a6bb", fg="white").pack(pady=50)

        # Function to create a statistics card
        def create_card(parent, title, count, x, y):
            frame = tk.Frame(parent, bg="white", bd=2, relief="groove")
            frame.place(x=x, y=y, width=300, height=150)

            tk.Label(frame, text=title, font=("Arial", 20, "bold"), bg="white", fg="#333").pack(pady=15)
            tk.Label(frame, text=str(count), font=("Arial", 36, "bold"), bg="white", fg="#72a6bb").pack()

        # Create cards dynamically
        create_card(statistics_frame, "Doctors", doctor_count, 150, 200)
        create_card(statistics_frame, "Patients", patient_count, 450, 200)
        create_card(statistics_frame, "Staff", staff_count, 750, 200)

        # Back button
        back_btn = tk.Button(statistics_frame, text="Back", font=("Arial", 14, "bold"), bg="white", fg="#333", command=lambda: self.show_frame("Dashboard"))
        back_btn.place(x=420, y=400, width=120, height=40)

        # Refresh button
        refresh_btn = tk.Button(statistics_frame, text="Refresh", font=("Arial", 14, "bold"), bg="#ffffff", fg="#333", command=refresh_data)
        refresh_btn.place(x=650, y=400, width=120, height=40)
    
if __name__ == "__main__":
    app = HospitalApp()
    app.mainloop()
