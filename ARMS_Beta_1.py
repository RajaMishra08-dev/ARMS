import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os
from tkinter import ttk


FILE = "students.json"
SUBJECTS = ["English", "Maths", "Physics", "Chemistry", "Biology", "Computer"]

BG, HDR, BTN, TXT = "#ECF0F1", "#2C3E50", "#3498DB", "white"
FH, FB = ("Segoe UI", 18, "bold"), ("Segoe UI", 12)


# ---------- FILE HANDLING ----------
def read_data():
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            json.dump({}, f)
    with open(FILE, "r") as f:
        return json.load(f)


def write_data(d):
    with open(FILE, "w") as f:
        json.dump(d, f, indent=4)


def exams():
    data = read_data()
    exam_set = set()
    for cls in data:
        for s in data[cls]:
            exam_set.update(s["exams"].keys())
    return sorted(exam_set)

def start_exam_entry(cls, exam):
    ...
def show_merit_list(cls, exam):
    ...

# ---------- COMMON UI ----------
def clear_entries(entries):
    for e in entries.values():
        e.delete(0, tk.END)


def create_button(parent, text, cmd):
    tk.Button(parent, text=text, command=cmd,
              bg=BTN, fg=TXT, font=FB,
              width=36, height=2).pack(pady=8)


# ---------- ADD STUDENT ----------
def add_student():
    w = tk.Toplevel(root)
    w.state("zoomed")
    w.config(bg=BG)

    tk.Label(w, text="Add Student", bg=BG, font=FH).pack(pady=20)

    f = tk.Frame(w, bg=BG)
    f.pack()

    # ---------- Roll ----------
    tk.Label(f, text="Roll", bg=BG).grid(row=0, column=0, pady=8)
    roll_entry = tk.Entry(f)   #input
    roll_entry.grid(row=0, column=1)

    # ---------- Name ----------
    tk.Label(f, text="Name", bg=BG).grid(row=1, column=0, pady=8)
    name_entry = tk.Entry(f)
    name_entry.grid(row=1, column=1)

    # ---------- Class (1–12, scrollable) ----------
    tk.Label(f, text="Class", bg=BG).grid(row=2, column=0, pady=8)

    class_var = tk.StringVar()   #dynamically updates
    class_box = ttk.Combobox(    #gives options list (value of class)
        f,
        textvariable=class_var,
        values=[str(i) for i in range(1, 13)], #expression works (inline), for loop won't work
        state="readonly",   #readonly lets you select (from ttk)
        height=4,
        width=18
    )
    class_box.grid(row=2, column=1)
    class_box.current(0)  #initial value of class  is 1

    # ---------- Section ----------
    tk.Label(f, text="Section", bg=BG).grid(row=3, column=0, pady=8)

    section_var = tk.StringVar()   #dynamically updates
    section_box = ttk.Combobox(   #gives options list (value of class)
        f,
        textvariable=section_var,
        state="readonly",   #readonly lets you select
        height=4,
        width=18
    )
    section_box.grid(row=3, column=1)

    # ---------- section update ------------
    def update_sections(event=None):   #special event is not required
        cls = class_var.get()

        if cls in [str(i) for i in range(1, 11)]: #Class 1-10 (inline)
            sections = ["A", "B", "C", "D"]
        else:   #class 11-12
            sections = ["Science", "Commerce", "Humanities"]

        section_box["values"] = sections
        section_box.current(0)

    class_box.bind("<<ComboboxSelected>>", update_sections) #special event name, connects to the function
    update_sections()  # initial call

    # ---------- Save -----------
    def save():
        r = roll_entry.get().strip()
        n = name_entry.get().strip()
        cls = class_var.get().strip()
        sec = section_var.get().strip()

        if not r or not n or not cls or not sec:   #if anything is missing
            messagebox.showerror("Error", "All fields required")
            return

        full_class = f"{cls}-{sec}"

        data = read_data()
        if full_class not in data:   #checks if class exist
            data[full_class] = []   #if no then creates a class 

        for s in data[full_class]:
            if s["roll"] == r:   #checks for duplicate roll number
                messagebox.showerror("Error", "Duplicate roll number")
                return

        data[full_class].append({
            "roll": r,
            "name": n,
            "exams": {}
        })

        write_data(data)
        messagebox.showinfo("Success", "Student added")
        w.destroy()

    tk.Button(
        w, text="Save Student", command=save,
        bg=BTN, fg=TXT, font=FB, width=20
    ).pack(pady=20)

# ---------- SEARCH ----------
def search_student():
    w = tk.Toplevel(root)
    w.geometry("400x320")
    w.config(bg=BG)

    tk.Label(w, text="Search Student", bg=BG, font=FH).pack(pady=10)

    f = tk.Frame(w, bg=BG)
    f.pack(pady=10)

    # Roll
    tk.Label(f, text="Roll", bg=BG).grid(row=0, column=0, pady=6)
    roll_entry = tk.Entry(f)
    roll_entry.grid(row=0, column=1)

    # Class
    tk.Label(f, text="Class", bg=BG).grid(row=1, column=0, pady=6)
    class_var = tk.StringVar()
    class_box = ttk.Combobox(
        f, textvariable=class_var,
        values=[str(i) for i in range(1, 13)],
        state="readonly", height=4, width=15
    )
    class_box.grid(row=1, column=1)
    class_box.current(0)

    # Section
    tk.Label(f, text="Section", bg=BG).grid(row=2, column=0, pady=6)
    section_var = tk.StringVar()
    section_box = ttk.Combobox(
        f, textvariable=section_var,
        state="readonly", height=4, width=15
    )
    section_box.grid(row=2, column=1)

    def update_sections(event=None):
        cls = class_var.get()
        if cls in [str(i) for i in range(1, 11)]:
            section_box["values"] = ["A", "B", "C", "D"]
        else:
            section_box["values"] = ["Science", "Commerce", "Humanities"]
        section_box.current(0)

    class_box.bind("<<ComboboxSelected>>", update_sections)
    update_sections()

    def search():
        r = roll_entry.get().strip()
        cls_key = f"{class_var.get()}-{section_var.get()}"

        data = read_data()
        result = ""
        found = False

        if cls_key in data:
            for s in data[cls_key]:
                if r == "" or s["roll"] == r:   #prints all students if missing roll number
                    found = True
                    result += f"Roll: {s['roll']}\nName: {s['name']}\n\n"
        if found==True:
            messagebox.showinfo("Result", result)
        else:
            messagebox.showinfo("No student found")

    tk.Button(w, text="Search", command=search,
              bg=BTN, fg=TXT, font=FB, width=15).pack(pady=15)

# ---------- ADD EXAM ----------
def add_exam():
    popup = tk.Toplevel(root)
    popup.title("Add Exam")
    popup.geometry("360x260")
    popup.config(bg=BG)
    popup.grab_set()

    f = tk.Frame(popup, bg=BG)
    f.pack(pady=20)

    tk.Label(f, text="Class").grid(row=0, column=0, pady=6)
    class_var = tk.StringVar()
    class_box = ttk.Combobox(
        f, textvariable=class_var,
        values=[str(i) for i in range(1, 13)],
        state="readonly", height=4
    )
    class_box.grid(row=0, column=1)
    class_box.current(0)

    tk.Label(f, text="Section").grid(row=1, column=0, pady=6)
    section_var = tk.StringVar()
    section_box = ttk.Combobox(f, textvariable=section_var, state="readonly")
    section_box.grid(row=1, column=1)

    tk.Label(f, text="Exam Name").grid(row=2, column=0, pady=6)
    exam_entry = tk.Entry(f)
    exam_entry.grid(row=2, column=1)

    def update_sections(*_):  #ignores all arguments
        if class_var.get() in [str(i) for i in range(1, 11)]:
            section_box["values"] = ["A", "B", "C", "D"]
        else:
            section_box["values"] = ["Science", "Commerce", "Humanities"]
        section_box.current(0)

    class_box.bind("<<ComboboxSelected>>", update_sections)
    update_sections()

    def proceed():
        cls_key = f"{class_var.get()}-{section_var.get()}"
        exam = exam_entry.get().strip()

        data = read_data()
        if cls_key not in data or not data[cls_key]:   #checks for student in the class
            messagebox.showerror("Error", "No students in this class")
            return

        popup.destroy()   #closes the popup
        start_exam_entry(cls_key, exam)

    tk.Button(popup, text="Enter", command=proceed,
              bg=BTN, fg=TXT, font=FB).pack(pady=15)

# ---------- EXAM MARK ENTRY ----------
def start_exam_entry(cls_key, exam):
    data = read_data()
    students = data[cls_key]
    index = 0

    w = tk.Toplevel(root)
    w.state("zoomed")
    w.config(bg=BG)

    title = tk.Label(w, font=FH, bg=BG)
    title.pack(pady=15)

    f = tk.Frame(w, bg=BG)
    f.pack()

    entries = {}
    for i, sub in enumerate(SUBJECTS):
        tk.Label(f, text=sub).grid(row=i, column=0, pady=6)
        e = tk.Entry(f)
        e.grid(row=i, column=1)
        entries[sub] = e

    def load_student():
        title.config(text=f"{students[index]['roll']} - {students[index]['name']}")
        for e in entries.values():
            e.delete(0, tk.END)

    def save_next():
        nonlocal index
        marks = {}

        for sub, entry in entries.items():
            if not entry.get().isdigit():   #checks for numerals
                messagebox.showerror("Error", "Invalid marks")
                return
            marks[sub] = float(entry.get())

        students[index]["exams"][exam] = marks
        index += 1

        if index == len(students):
            data[cls_key] = students
            write_data(data)
            messagebox.showinfo("Done", "All marks saved")
            w.destroy()
        else:
            load_student()

    tk.Button(w, text="Save & Next", command=save_next,
              bg=BTN, fg=TXT, font=FB).pack(pady=20)

    load_student()

# ---------- MERIT LIST (CLASS-WISE) -----------
def merit_list():
    popup = tk.Toplevel(root)
    popup.title("Merit List")
    popup.geometry("380x300")
    popup.config(bg=BG)
    popup.grab_set()

    tk.Label(popup, text="Merit List", bg=BG, font=FH).pack(pady=10)

    f = tk.Frame(popup, bg=BG)
    f.pack(pady=10)

    data = read_data()

    # ---------- Class sections from JSON ----------
    class_section_map = {}
    for key in data.keys():
        cls, sec = key.split("-", 1)   #split into 2 parts
        class_section_map.setdefault(cls, []).append(sec)

    class_list = sorted(class_section_map.keys(), key=int)   #sorts the keys numerically and ads to the list

    # ---------- Class ----------
    tk.Label(f, text="Class", bg=BG).grid(row=0, column=0, pady=6)
    class_var = tk.StringVar()
    class_box = ttk.Combobox(
        f,
        textvariable=class_var,
        values=class_list,
        state="readonly",
        height=4,
        width=15
    )
    class_box.grid(row=0, column=1)
    class_box.current(0)

    # ---------- Section ----------
    tk.Label(f, text="Section", bg=BG).grid(row=1, column=0, pady=6)
    section_var = tk.StringVar()
    section_box = ttk.Combobox(
        f,
        textvariable=section_var,
        state="readonly",
        height=4,
        width=15
    )
    section_box.grid(row=1, column=1)

    # ---------- Exam ----------
    tk.Label(f, text="Exam Name", bg=BG).grid(row=2, column=0, pady=6)
    exam_var = tk.StringVar()
    exam_box = ttk.Combobox(
        f,
        textvariable=exam_var,
        state="readonly",
        width=15
    )
    exam_box.grid(row=2, column=1)

    # ---------- Update Exams ----------
    def update_exams(event=None):
        cls_key = f"{class_var.get()}-{section_var.get()}"
        exam_set = set()

        if cls_key in data:
            for s in data[cls_key]:
                exam_set.update(s["exams"].keys())

        exam_list = sorted(exam_set)

        if exam_list:
            exam_box["values"] = exam_list   #from clas section part
            exam_box.current(0)
            exam_box.config(state="readonly")
        else:
            exam_box["values"] = []
            exam_var.set("No exams added")
            exam_box.config(state="disabled")

    # ---------- Update Sections ----------
    def update_sections(event=None):
        cls = class_var.get()
        sections = class_section_map.get(cls, [])

        section_box["values"] = sections
        if sections:
            section_box.current(0)
            update_exams()
        else:
            section_var.set("")
            exam_box["values"] = []
            exam_var.set("")
            exam_box.config(state="disabled")

    class_box.bind("<<ComboboxSelected>>", update_sections)
    section_box.bind("<<ComboboxSelected>>", update_exams)

    update_sections()  # initial load

    # ----------- Proceed ----------
    def proceed():
        cls_key = f"{class_var.get()}-{section_var.get()}"
        exam = exam_var.get()

        if exam_box.cget("state") == "disabled":
            messagebox.showerror(
                "No Exams",
                "No exams have been added for this class.\nPlease add an exam first."
            )
            return

        popup.destroy()
        show_merit_list(cls_key, exam)

    tk.Button(
        popup, text="Enter", command=proceed,
        bg=BTN, fg=TXT, font=FB, width=15
    ).pack(pady=15)

    popup.bind("<Return>", lambda e: proceed())

def show_merit_list(cls_key, exam):
    ranked_students = []
    students_data = read_data()
    class_students = students_data[cls_key]

    for student in class_students:
        if exam in student["exams"]:
            exam_marks = student["exams"][exam]
            total_marks = sum(exam_marks.values())
            
            num_subjects = len(exam_marks)
            if num_subjects > 0:
                percentage = (total_marks / (num_subjects))
            else:
                percentage = 0
            
            ranked_students.append({
                "roll": student["roll"],
                "name": student["name"],
                "marks": exam_marks,
                "percentage": percentage,
                "total": total_marks
            })
    
    # Sort by percentage (descending), then total marks, then roll number
    ranked_students.sort(key=lambda x: (-x["percentage"], -x["total"], int(x["roll"])))
    
    # Create display window
    w = tk.Toplevel(root)
    w.title(f"Merit List - {cls_key} - {exam}")
    w.state("zoomed")
    w.config(bg=BG)
    
    # Title
    tk.Label(
        w, 
        text=f"Merit List - {cls_key} - {exam}",
        bg=BG, 
        font=("Arial", 16, "bold")
    ).pack(pady=20)
    
    # Create frame for table
    frame = tk.Frame(w, bg=BG)
    frame.pack(fill="both", expand=True, padx=20, pady=10)
    
    # Create text widget for display
    t = tk.Text(frame, font=("Consolas", 11), wrap="none")
    
    # Add scrollbars
    y_scrollbar = tk.Scrollbar(frame, orient="vertical", command=t.yview)
    x_scrollbar = tk.Scrollbar(frame, orient="horizontal", command=t.xview)
    t.configure(yscrollcommand=y_scrollbar.set, xscrollcommand=x_scrollbar.set)
    
    # Grid layout for scrollbars
    t.grid(row=0, column=0, sticky="nsew")
    y_scrollbar.grid(row=0, column=1, sticky="ns")
    x_scrollbar.grid(row=1, column=0, sticky="ew")
    
    # Configure grid weights
    frame.grid_rowconfigure(0, weight=1)
    frame.grid_columnconfigure(0, weight=1)
    
    # Header
    header = f"{'Rank':<6} {'Roll':<8} {'Name':<25} "
    subjects = list(ranked_students[0]["marks"].keys()) if ranked_students else []
    for sub in subjects:
        header += f"{sub:<10} "
    header += f"{'Total':<8} {'Percentage':<12}\n"
    header += "=" * (80 + len(subjects) * 10) + "\n"
    
    t.insert("end", header)
    
    # Student data
    for rank, student in enumerate(ranked_students, start=1):
        line = f"{rank:<6} {student['roll']:<8} {student['name']:<25} "
        
        # Add marks for each subject
        for sub in subjects:
            mark = student["marks"].get(sub, 0)
            line += f"{mark:<10} "
        
        # Add total and percentage
        line += f"{student['total']:<8} {student['percentage']:<12.2f}%\n"
        t.insert("end", line)
    
    # Summary
    t.insert("end", "\n" + "=" * (80 + len(subjects) * 10) + "\n")
    t.insert("end", f"Total Students: {len(ranked_students)}\n")
    
    if ranked_students:
        t.insert("end", f"Highest Percentage: {ranked_students[0]['percentage']:.2f}%\n")
        t.insert("end", f"Average Percentage: {sum(s['percentage'] for s in ranked_students)/len(ranked_students):.2f}%\n")
    
    t.config(state="disabled")

# ---------- MAIN ----------
root = tk.Tk()
root.title("Student Result Management System")
root.attributes("-fullscreen", True)
root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))

tk.Frame(root, bg=HDR, height=80).pack(fill="x")
tk.Label(root, text="Student Result Management System",
         bg=HDR, fg="white", font=FH).place(relx=0.5, y=40, anchor="center")

c = tk.Frame(root, bg=BG)
c.pack(expand=True)

create_button(c, "Add Student", add_student)
create_button(c, "Search Student", search_student)
create_button(c, "Add New Exam", add_exam)
create_button(c, "Class-wise Merit List", merit_list)
create_button(c, "Exit", root.destroy)

root.mainloop()
