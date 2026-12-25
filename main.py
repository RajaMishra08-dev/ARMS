import sys
import mysql.connector as sql
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


SUBJECTS = [
    "English",
    "Maths",
    "Physics",
    "Chemistry",
    "Biology",
    "Computer",
]

CLASSES = []
for class_number in range(1, 13):
    class_name = str(class_number)
    CLASSES.append(class_name)


def windows_dark_mode():
    if sys.platform == "win32":
        try:
            import winreg

            registry_path = (
                r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
            )

            registry_key = winreg.OpenKey(
                winreg.HKEY_CURRENT_USER,
                registry_path,
            )

            value_and_type = winreg.QueryValueEx(
                registry_key,
                "AppsUseLightTheme",
            )

            winreg.CloseKey(registry_key)

            theme_value = value_and_type[0]

            if theme_value == 0:
                return True
            else:
                return False

        except FileNotFoundError:
            return False
        except OSError:
            return False
    else:
        return False


def dark_title_bar(window):
    if sys.platform == "win32":
        try:
            import ctypes

            window.update_idletasks()

            dark_mode_value = ctypes.c_int(1)
            window_id = window.winfo_id()
            window_handle = ctypes.windll.user32.GetParent(window_id)
            dark_mode_attributes = [20, 19]

            for attribute_number in dark_mode_attributes:
                result = ctypes.windll.dwmapi.DwmSetWindowAttribute(
                    window_handle,
                    attribute_number,
                    ctypes.byref(dark_mode_value),
                    ctypes.sizeof(dark_mode_value),
                )

                if result == 0:
                    break

        except AttributeError:
            pass
        except OSError:
            pass
    else:
        return


def apply_dark_title_bar(window):
    dark_title_bar(window)


def apply_windows_theme(root):
    dark_mode_is_active = windows_dark_mode()

    if dark_mode_is_active == True:
        C1 = "#202020"
        C2 = "#f2f2f2"
        C3 = "#2d2d2d"
        C4 = "#3a3a3a"
        C5 = "#5a5a5a"

        root.configure(bg=C1)

        root.option_add("*Background", C1)
        root.option_add("*Foreground", C2)
        root.option_add("*activeBackground", C4)
        root.option_add("*activeForeground", C2)
        root.option_add("*highlightBackground", C1)
        root.option_add("*Button.Background", C3)
        root.option_add("*Entry.Background", C3)
        root.option_add("*Entry.Foreground", C2)
        root.option_add("*Entry.insertBackground", C2)
        root.option_add("*Text.Background", C3)
        root.option_add("*Text.Foreground", C2)
        root.option_add("*Text.insertBackground", C2)
        root.option_add("*Scrollbar.Background", C3)
        root.option_add("*Scrollbar.troughColor", C1)

        style = ttk.Style(root)

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure(
            "TCombobox",
            fieldbackground=C3,
            background=C3,
            foreground=C2,
            arrowcolor=C2,
            bordercolor=C5,
            lightcolor=C3,
            darkcolor=C3,
        )

        field_background_states = []
        field_background_states.append(("readonly", C3))
        field_background_states.append(("disabled", C1))

        foreground_states = []
        foreground_states.append(("readonly", C2))
        foreground_states.append(("disabled", C5))

        select_background_states = []
        select_background_states.append(("readonly", C3))

        select_foreground_states = []
        select_foreground_states.append(("readonly", C2))

        style.map(
            "TCombobox",
            fieldbackground=field_background_states,
            foreground=foreground_states,
            selectbackground=select_background_states,
            selectforeground=select_foreground_states,
        )

        root.after(0, apply_dark_title_bar, root)
    else:
        return


def default_sections(class_name):
    lower_classes = []

    for class_number in range(1, 11):
        class_number_as_text = str(class_number)
        lower_classes.append(class_number_as_text)

    if class_name in lower_classes:
        sections = ["A", "B", "C", "D"]
    else:
        sections = ["Science", "Commerce", "Humanities"]

    return sections


def create_window(root, title="", size=None, zoomed=False, modal=False):
    window = tk.Toplevel(root)

    if title != "":
        window.title(title)
    else:
        pass

    if zoomed == True:
        window.state("zoomed")
    else:
        if size is not None:
            window.geometry(size)
        else:
            pass

    if modal == True:
        window.grab_set()
    else:
        pass

    # Escape returns to the previous screen by closing this window.
    window.bind("<Escape>", lambda event: window.destroy())

    dark_mode_is_active = windows_dark_mode()

    if dark_mode_is_active == True:
        window.configure(bg="#202020")
        window.after(0, apply_dark_title_bar, window)
    else:
        pass

    return window


def create_heading(parent, text, pady=15):
    heading_label = tk.Label(parent, text=text)
    heading_label.pack(pady=pady)
    return heading_label


def create_form(parent, pady=10):
    form_frame = tk.Frame(parent)
    form_frame.pack(pady=pady)
    return form_frame


def create_button(parent, text, command, width=36, height=2, pady=8):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        width=width,
        height=height,
    )
    button.pack(pady=pady)
    return button


def create_entry(parent, label, row, pady=6):
    entry_label = tk.Label(parent, text=label)
    entry_label.grid(row=row, column=0, pady=pady)

    entry_box = tk.Entry(parent)
    entry_box.grid(row=row, column=1)

    return entry_box


def clear_entries(entries):
    for entry_name in entries:
        entry_box = entries[entry_name]
        entry_box.delete(0, tk.END)


def create_combobox(
    parent,
    label,
    row,
    values=None,
    width=18,
    height=4,
    on_select=None,
    default_index=0,
    pady=6,
):
    combobox_label = tk.Label(parent, text=label)
    combobox_label.grid(row=row, column=0, pady=pady)

    selected_value = tk.StringVar()

    if values is None:
        combobox_values = []
    else:
        combobox_values = values

    combobox = ttk.Combobox(
        parent,
        textvariable=selected_value,
        values=combobox_values,
        state="readonly",
        height=height,
        width=width,
    )
    combobox.grid(row=row, column=1)

    values_are_available = len(combobox_values) > 0
    default_is_available = default_index is not None

    if values_are_available == True and default_is_available == True:
        combobox.current(default_index)
    else:
        pass

    if on_select is not None:
        combobox.bind("<<ComboboxSelected>>", on_select)
    else:
        pass

    return selected_value, combobox


def set_combobox_values(combobox, selected_value, values, empty_text=""):
    combobox["values"] = values

    if len(values) > 0:
        combobox.config(state="readonly")
        combobox.current(0)
    else:
        selected_value.set(empty_text)
        combobox.config(state="disabled")


def create_class_section_picker(
    parent,
    start_row=0,
    classes=None,
    get_sections=default_sections,
    width=18,
    on_change=None,
):
    if classes is None:
        available_classes = CLASSES
    else:
        available_classes = classes

    class_result = create_combobox(
        parent=parent,
        label="Class",
        row=start_row,
        values=available_classes,
        width=width,
    )
    class_variable = class_result[0]
    class_combobox = class_result[1]

    section_result = create_combobox(
        parent=parent,
        label="Section",
        row=start_row + 1,
        values=[],
        width=width,
    )
    section_variable = section_result[0]
    section_combobox = section_result[1]

    def run_change_function():
        if on_change is not None:
            selected_class = class_variable.get()
            selected_section = section_variable.get()
            on_change(selected_class, selected_section)
        else:
            pass

    def update_sections(event=None):
        selected_class = class_variable.get()
        available_sections = get_sections(selected_class)

        set_combobox_values(
            section_combobox,
            section_variable,
            available_sections,
        )

        run_change_function()

    def section_was_selected(event=None):
        run_change_function()

    def get_class_section_key():
        selected_class = class_variable.get()
        selected_section = section_variable.get()
        class_section_key = selected_class + "-" + selected_section
        return class_section_key

    class_combobox.bind("<<ComboboxSelected>>", update_sections)
    section_combobox.bind("<<ComboboxSelected>>", section_was_selected)

    update_sections()

    picker = {}
    picker["class_var"] = class_variable
    picker["class_box"] = class_combobox
    picker["section_var"] = section_variable
    picker["section_box"] = section_combobox
    picker["key"] = get_class_section_key

    return picker


def create_scrolled_text(parent):
    text_frame = tk.Frame(parent)
    text_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10,
    )

    text_box = tk.Text(text_frame, wrap="none")

    vertical_scrollbar = tk.Scrollbar(
        text_frame,
        orient="vertical",
        command=text_box.yview,
    )

    horizontal_scrollbar = tk.Scrollbar(
        text_frame,
        orient="horizontal",
        command=text_box.xview,
    )

    text_box.configure(
        yscrollcommand=vertical_scrollbar.set,
        xscrollcommand=horizontal_scrollbar.set,
    )

    text_box.grid(row=0, column=0, sticky="nsew")
    vertical_scrollbar.grid(row=0, column=1, sticky="ns")
    horizontal_scrollbar.grid(row=1, column=0, sticky="ew")

    text_frame.grid_rowconfigure(0, weight=1)
    text_frame.grid_columnconfigure(0, weight=1)

    return text_box


def validate_marks(raw_marks):
    converted_marks = {}

    for subject_name in raw_marks:
        entered_value = raw_marks[subject_name]
        value_without_spaces = entered_value.strip()

        if value_without_spaces.isdigit() == True:
            mark_as_number = float(value_without_spaces)
            converted_marks[subject_name] = mark_as_number
        else:
            error_message = "Invalid marks for " + subject_name
            return None, error_message

    return converted_marks, None


def get_roll_number_for_sorting(student_result):
    roll_number = student_result["roll"]
    roll_number_as_text = str(roll_number)

    if roll_number_as_text.isdigit() == True:
        roll_number_as_integer = int(roll_number_as_text)
    else:
        roll_number_as_integer = 0

    return roll_number_as_integer


def compare_student_results(student_result):
    percentage = student_result["percentage"]
    total = student_result["total"]
    roll_number = get_roll_number_for_sorting(student_result)

    sort_values = (
        -percentage,
        -total,
        roll_number,
    )

    return sort_values


def rank_students(students, exam):
    ranked_students = []

    for student in students:
        student_exams = student.get("exams", {})
        marks = student_exams.get(exam)

        if marks is None:
            continue
        else:
            pass

        total_marks = 0

        for subject_name in marks:
            subject_mark = marks[subject_name]
            total_marks = total_marks + subject_mark

        number_of_subjects = len(marks)

        if number_of_subjects > 0:
            percentage = total_marks / number_of_subjects
        else:
            percentage = 0

        student_result = {}
        student_result["roll"] = student["roll"]
        student_result["name"] = student["name"]
        student_result["marks"] = marks
        student_result["total"] = total_marks
        student_result["percentage"] = percentage

        ranked_students.append(student_result)

    ranked_students.sort(key=compare_student_results)

    return ranked_students


def format_merit_table(ranked_students):
    subjects = []

    if len(ranked_students) > 0:
        first_student = ranked_students[0]
        first_student_marks = first_student["marks"]

        for subject_name in first_student_marks:
            subjects.append(subject_name)
    else:
        pass

    line_width = 80 + len(subjects) * 10

    output = ""
    output = output + f"{'Rank':<6} "
    output = output + f"{'Roll':<8} "
    output = output + f"{'Name':<25} "

    for subject_name in subjects:
        output = output + f"{subject_name:<10} "

    output = output + f"{'Total':<8} "
    output = output + f"{'Percentage':<12}"
    output = output + "\n"
    output = output + "=" * line_width
    output = output + "\n"

    rank_number = 1

    for student_result in ranked_students:
        roll_number = student_result["roll"]
        student_name = student_result["name"]
        student_marks = student_result["marks"]
        total_marks = student_result["total"]
        percentage = student_result["percentage"]

        output = output + f"{rank_number:<6} "
        output = output + f"{roll_number:<8} "
        output = output + f"{student_name:<25} "

        for subject_name in subjects:
            if subject_name in student_marks:
                subject_mark = student_marks[subject_name]
            else:
                subject_mark = 0

            output = output + f"{subject_mark:<10} "

        output = output + f"{total_marks:<8} "
        output = output + f"{percentage:<12.2f}%"
        output = output + "\n"

        rank_number = rank_number + 1

    output = output + "\n"
    output = output + "=" * line_width
    output = output + "\n"

    number_of_students = len(ranked_students)
    output = output + "Total Students: " + str(number_of_students) + "\n"

    if number_of_students > 0:
        total_of_all_percentages = 0

        for student_result in ranked_students:
            percentage = student_result["percentage"]
            total_of_all_percentages = total_of_all_percentages + percentage

        average_percentage = total_of_all_percentages / number_of_students
        highest_percentage = ranked_students[0]["percentage"]

        output = output + f"Highest Percentage: {highest_percentage:.2f}%\n"
        output = output + f"Average Percentage: {average_percentage:.2f}%\n"
    else:
        pass

    return output


def add_student(
    root,
    on_save,
    classes=None,
    get_sections=default_sections,
):
    window = create_window(
        root,
        title="Add Student",
        zoomed=True,
    )

    create_heading(
        window,
        text="Add Student",
        pady=20,
    )

    form_frame = create_form(window, pady=0)

    roll_entry = create_entry(
        form_frame,
        label="Roll",
        row=0,
        pady=8,
    )

    name_entry = create_entry(
        form_frame,
        label="Name",
        row=1,
        pady=8,
    )

    class_section_picker = create_class_section_picker(
        parent=form_frame,
        start_row=2,
        classes=classes,
        get_sections=get_sections,
    )

    def save_student_from_form():
        roll_number = roll_entry.get()
        roll_number = roll_number.strip()

        student_name = name_entry.get()
        student_name = student_name.strip()

        class_variable = class_section_picker["class_var"]
        class_name = class_variable.get()

        section_variable = class_section_picker["section_var"]
        section_name = section_variable.get()

        roll_is_missing = roll_number == ""
        name_is_missing = student_name == ""
        class_is_missing = class_name == ""
        section_is_missing = section_name == ""

        if roll_is_missing == True:
            form_is_complete = False
        elif name_is_missing == True:
            form_is_complete = False
        elif class_is_missing == True:
            form_is_complete = False
        elif section_is_missing == True:
            form_is_complete = False
        else:
            form_is_complete = True

        if form_is_complete == False:
            messagebox.showerror(
                "Error",
                "All fields required",
                parent=window,
            )
            return
        else:
            pass

        save_result = on_save(
            roll_number,
            student_name,
            class_name,
            section_name,
        )

        save_was_successful = save_result[0]
        save_message = save_result[1]

        if save_was_successful == True:
            if save_message:
                success_message = save_message
            else:
                success_message = "Student added"

            messagebox.showinfo(
                "Success",
                success_message,
                parent=window,
            )
            window.destroy()
        else:
            messagebox.showerror(
                "Error",
                save_message,
                parent=window,
            )

    create_button(
        window,
        text="Save Student",
        command=save_student_from_form,
        width=20,
        height=1,
        pady=20,
    )

    # Enter saves the student from any field in this form.
    window.bind("<Return>", lambda event: save_student_from_form())

    return window


def search_student(
    root,
    on_search,
    classes=None,
    get_sections=default_sections,
):
    window = create_window(
        root,
        title="Search Student",
        size="400x320",
    )

    create_heading(
        window,
        text="Search Student",
        pady=10,
    )

    form_frame = create_form(window)

    roll_entry = create_entry(
        form_frame,
        label="Roll",
        row=0,
    )

    class_section_picker = create_class_section_picker(
        parent=form_frame,
        start_row=1,
        classes=classes,
        get_sections=get_sections,
        width=15,
    )

    def search_for_student():
        roll_number = roll_entry.get()
        roll_number = roll_number.strip()

        get_key_function = class_section_picker["key"]
        class_section_key = get_key_function()

        search_results = on_search(
            roll_number,
            class_section_key,
        )

        if len(search_results) > 0:
            result_text = ""

            for student in search_results:
                student_roll = student["roll"]
                student_name = student["name"]

                result_text = result_text + "Roll: " + str(student_roll) + "\n"
                result_text = result_text + "Name: " + str(student_name) + "\n\n"

            messagebox.showinfo(
                "Result",
                result_text,
                parent=window,
            )
        else:
            messagebox.showinfo(
                "Result",
                "No student found",
                parent=window,
            )

    create_button(
        window,
        text="Search",
        command=search_for_student,
        width=15,
        height=1,
        pady=15,
    )

    window.bind("<Return>", lambda event: search_for_student())

    return window


def add_exam(
    root,
    get_students,
    on_complete,
    subjects=SUBJECTS,
    classes=None,
    get_sections=default_sections,
):
    popup_window = create_window(
        root,
        title="Add Exam",
        size="360x260",
        modal=True,
    )

    form_frame = create_form(popup_window, pady=20)

    class_section_picker = create_class_section_picker(
        parent=form_frame,
        start_row=0,
        classes=classes,
        get_sections=get_sections,
    )

    exam_entry = create_entry(
        form_frame,
        label="Exam Name",
        row=2,
    )

    def proceed_to_mark_entry():
        get_key_function = class_section_picker["key"]
        class_section_key = get_key_function()

        exam_name = exam_entry.get()
        exam_name = exam_name.strip()

        if exam_name == "":
            messagebox.showerror(
                "Error",
                "Exam name required",
                parent=popup_window,
            )
            return
        else:
            pass

        students = get_students(class_section_key)

        if len(students) == 0:
            messagebox.showerror(
                "Error",
                "No students in this class",
                parent=popup_window,
            )
            return
        else:
            pass

        popup_window.destroy()

        def complete_exam(mark_collection):
            on_complete(
                class_section_key,
                exam_name,
                mark_collection,
            )

        start_exam_entry(
            root,
            students,
            exam_name,
            subjects,
            complete_exam,
        )

    create_button(
        popup_window,
        text="Enter",
        command=proceed_to_mark_entry,
        width=15,
        height=1,
        pady=15,
    )

    popup_window.bind("<Return>", lambda event: proceed_to_mark_entry())

    return popup_window


def start_exam_entry(
    root,
    students,
    exam,
    subjects,
    on_complete,
):
    collected_marks = {}
    current_student_index = 0

    window_title = "Marks - " + exam
    window = create_window(
        root,
        title=window_title,
        zoomed=True,
    )

    student_title = create_heading(window, text="")
    form_frame = create_form(window, pady=0)

    mark_entries = {}
    row_number = 0

    for subject_name in subjects:
        mark_entry = create_entry(
            form_frame,
            label=subject_name,
            row=row_number,
        )
        mark_entries[subject_name] = mark_entry
        row_number = row_number + 1

    def load_current_student():
        current_student = students[current_student_index]
        roll_number = current_student["roll"]
        student_name = current_student["name"]

        title_text = str(roll_number) + " - " + str(student_name)
        student_title.config(text=title_text)

        clear_entries(mark_entries)

    def save_marks_and_load_next_student():
        nonlocal current_student_index

        raw_marks = {}

        for subject_name in mark_entries:
            mark_entry = mark_entries[subject_name]
            entered_mark = mark_entry.get()
            raw_marks[subject_name] = entered_mark

        validation_result = validate_marks(raw_marks)
        converted_marks = validation_result[0]
        error_message = validation_result[1]

        if error_message is not None:
            messagebox.showerror(
                "Error",
                error_message,
                parent=window,
            )
            return
        else:
            pass

        current_student = students[current_student_index]
        roll_number = current_student["roll"]
        collected_marks[roll_number] = converted_marks

        current_student_index = current_student_index + 1
        number_of_students = len(students)

        if current_student_index == number_of_students:
            on_complete(collected_marks)

            messagebox.showinfo(
                "Done",
                "All marks saved",
                parent=window,
            )

            window.destroy()
        else:
            load_current_student()

    create_button(
        window,
        text="Save & Next",
        command=save_marks_and_load_next_student,
        width=15,
        height=1,
        pady=20,
    )

    window.bind("<Return>", lambda event: save_marks_and_load_next_student())

    load_current_student()

    return window


def get_class_number_for_sorting(class_name):
    if class_name.isdigit() == True:
        class_number = int(class_name)
    else:
        class_number = 0

    return class_number


def merit_list(
    root,
    class_section_map,
    get_exams,
    get_students,
):
    popup_window = create_window(
        root,
        title="Merit List",
        size="380x300",
        modal=True,
    )

    create_heading(
        popup_window,
        text="Merit List",
        pady=10,
    )

    form_frame = create_form(popup_window)

    available_classes = []
    for class_name in class_section_map:
        available_classes.append(class_name)

    available_classes.sort(key=get_class_number_for_sorting)

    exam_result = create_combobox(
        parent=form_frame,
        label="Exam Name",
        row=2,
        values=[],
        width=15,
    )
    exam_variable = exam_result[0]
    exam_combobox = exam_result[1]

    def get_sections_from_map(class_name):
        if class_name in class_section_map:
            sections = class_section_map[class_name]
        else:
            sections = []

        return sections

    def refresh_exams(class_name, section_name):
        if section_name != "":
            class_section_key = class_name + "-" + section_name
            available_exams = get_exams(class_section_key)
            empty_text = "No exams added"
        else:
            available_exams = []
            empty_text = ""

        set_combobox_values(
            exam_combobox,
            exam_variable,
            available_exams,
            empty_text,
        )

    class_section_picker = create_class_section_picker(
        parent=form_frame,
        start_row=0,
        classes=available_classes,
        get_sections=get_sections_from_map,
        width=15,
        on_change=refresh_exams,
    )

    def show_selected_merit_list():
        combobox_state = exam_combobox.cget("state")
        combobox_state_as_text = str(combobox_state)

        if combobox_state_as_text == "disabled":
            messagebox.showerror(
                "No Exams",
                "No exams have been added for this class.\n"
                "Please add an exam first.",
                parent=popup_window,
            )
            return
        else:
            pass

        get_key_function = class_section_picker["key"]
        class_section_key = get_key_function()
        exam_name = exam_variable.get()

        students = get_students(class_section_key)
        ranked_students = rank_students(students, exam_name)

        title = "Merit List - " + class_section_key + " - " + exam_name

        popup_window.destroy()

        show_merit_list(
            root,
            title,
            ranked_students,
        )

    def enter_key_was_pressed(event=None):
        show_selected_merit_list()

    create_button(
        popup_window,
        text="Enter",
        command=show_selected_merit_list,
        width=15,
        height=1,
        pady=15,
    )

    popup_window.bind("<Return>", enter_key_was_pressed)

    return popup_window


def show_merit_list(root, title, ranked_students):
    window = create_window(
        root,
        title=title,
        zoomed=True,
    )

    title_label = tk.Label(window, text=title)
    title_label.pack(pady=20)

    text_box = create_scrolled_text(window)
    merit_table = format_merit_table(ranked_students)

    text_box.insert("end", merit_table)
    text_box.config(state="disabled")

    return window


def build_main_window(title, menu):
    root = tk.Tk()

    apply_windows_theme(root)

    root.title(title)
    root.attributes("-fullscreen", True)

    def leave_fullscreen(event=None):
        root.attributes("-fullscreen", False)

    root.bind("<Escape>", leave_fullscreen)

    top_space = tk.Frame(root, height=80)
    top_space.pack(fill="x")

    title_label = tk.Label(root, text=title)
    title_label.place(
        relx=0.5,
        y=40,
        anchor="center",
    )

    menu_frame = tk.Frame(root)
    menu_frame.pack(expand=True)

    def create_menu_command(callback_function):
        def run_menu_command():
            callback_function(root)

        return run_menu_command

    for menu_item in menu:
        button_text = menu_item[0]
        callback_function = menu_item[1]
        button_command = create_menu_command(callback_function)

        create_button(
            menu_frame,
            text=button_text,
            command=button_command,
        )

    create_button(
        menu_frame,
        text="Exit",
        command=root.destroy,
    )

    return root

#DATABASE FUNCTIONS

def connect_database():
    conn = sql.connect(
        host="localhost",
        user="root",
        password="123456",
        database="school",
        use_pure=True,
    )
    return conn


def setup_database():
    conn = sql.connect(
        host="localhost",
        user="root",
        password="123456",
        use_pure=True,
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS school")
    cursor.close()
    conn.close()


    conn = connect_database()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            ID INT,
            CLASS VARCHAR(3),
            SECTION VARCHAR(10),
            ROLL_NO TINYINT,
            NAME VARCHAR(30),
            PRIMARY KEY (CLASS, SECTION, ROLL_NO)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS exams (
            CLASS VARCHAR(3),
            SECTION VARCHAR(10),
            EXAM_NAME VARCHAR(50),
            PRIMARY KEY (CLASS, SECTION, EXAM_NAME)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS marks (
            CLASS VARCHAR(3),
            SECTION VARCHAR(10),
            ROLL_NO TINYINT,
            EXAM_NAME VARCHAR(50),
            SUBJECT VARCHAR(30),
            MARKS DECIMAL(6, 2),
            PRIMARY KEY (CLASS, SECTION, ROLL_NO, EXAM_NAME, SUBJECT)
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()


def save_student(roll_number, student_name, class_name, section_name):
    conn = None
    cursor = None

    try:
        conn = connect_database()
        cursor = conn.cursor()

        # Find the next ID number.
        cursor.execute("SELECT MAX(ID) FROM students")
        result = cursor.fetchone()
        last_id = result[0]

        if last_id is None:
            student_id = 1
        else:
            student_id = last_id + 1

        query = """
            INSERT INTO students (ID, CLASS, SECTION, ROLL_NO, NAME)
            VALUES (%s, %s, %s, %s, %s)
        """
        values = (
            student_id,
            class_name,
            section_name,
            int(roll_number),
            student_name,
        )
        cursor.execute(query, values)
        conn.commit()
        return True, "Student added successfully."

    except sql.IntegrityError:
        return False, "This roll number already exists in that class and section."

    except (sql.Error, ValueError) as error:
        return False, "Could not save student: " + str(error)

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def find_student(roll_number, class_section_key):
    class_name, section_name = class_section_key.split("-", 1)
    students = []
    conn = None
    cursor = None

    try:
        conn = connect_database()
        cursor = conn.cursor()

        if roll_number == "":
            query = """
                SELECT ROLL_NO, NAME
                FROM students
                WHERE CLASS = %s AND SECTION = %s
                ORDER BY ROLL_NO
            """
            values = (class_name, section_name)
        else:
            query = """
                SELECT ROLL_NO, NAME
                FROM students
                WHERE CLASS = %s AND SECTION = %s AND ROLL_NO = %s
                ORDER BY ROLL_NO
            """
            values = (class_name, section_name, int(roll_number))

        cursor.execute(query, values)
        rows = cursor.fetchall()

        for row in rows:
            student = {}
            student["roll"] = row[0]
            student["name"] = row[1]
            students.append(student)

        return students

    except (sql.Error, ValueError) as error:
        messagebox.showerror("Database Error", str(error))
        return []

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def save_marks(class_section_key, exam_name, marks_for_students):
    class_name, section_name = class_section_key.split("-", 1)
    conn = None
    cursor = None

    try:
        conn = connect_database()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT IGNORE INTO exams (CLASS, SECTION, EXAM_NAME)
            VALUES (%s, %s, %s)
            """,
            (class_name, section_name, exam_name),
        )

        for roll_number in marks_for_students:
            subject_marks = marks_for_students[roll_number]

            for subject_name in subject_marks:
                mark = subject_marks[subject_name]
                cursor.execute(
                    """
                    INSERT INTO marks
                    (CLASS, SECTION, ROLL_NO, EXAM_NAME, SUBJECT, MARKS)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    ON DUPLICATE KEY UPDATE MARKS = VALUES(MARKS)
                    """,
                    (
                        class_name,
                        section_name,
                        int(roll_number),
                        exam_name,
                        subject_name,
                        mark,
                    ),
                )

        conn.commit()

    except sql.Error as error:
        if conn is not None:
            conn.rollback()
        messagebox.showerror("Database Error", "Could not save marks: " + str(error))

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_exams(class_section_key):
    class_name, section_name = class_section_key.split("-", 1)
    exams = []
    conn = None
    cursor = None

    try:
        conn = connect_database()
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT EXAM_NAME
            FROM exams
            WHERE CLASS = %s AND SECTION = %s
            ORDER BY EXAM_NAME
            """,
            (class_name, section_name),
        )
        rows = cursor.fetchall()

        for row in rows:
            exams.append(row[0])

        return exams

    except sql.Error as error:
        messagebox.showerror("Database Error", str(error))
        return []

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_class_section_map():
    class_section_map = {}
    conn = None
    cursor = None

    try:
        conn = connect_database()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT DISTINCT CLASS, SECTION FROM students ORDER BY CLASS, SECTION"
        )
        rows = cursor.fetchall()

        for row in rows:
            class_name = row[0]
            section_name = row[1]

            if class_name not in class_section_map:
                class_section_map[class_name] = []

            class_section_map[class_name].append(section_name)

        return class_section_map

    except sql.Error as error:
        messagebox.showerror("Database Error", str(error))
        return {}

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()


def get_students(class_section_key):
    class_name, section_name = class_section_key.split("-", 1)
    students = []
    students_by_roll = {}
    conn = None
    cursor = None

    try:
        conn = connect_database()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT ROLL_NO, NAME
            FROM students
            WHERE CLASS = %s AND SECTION = %s
            ORDER BY ROLL_NO
            """,
            (class_name, section_name),
        )
        student_rows = cursor.fetchall()

        for row in student_rows:
            student = {}
            student["roll"] = row[0]
            student["name"] = row[1]
            student["exams"] = {}
            students.append(student)
            students_by_roll[row[0]] = student

        cursor.execute(
            """
            SELECT ROLL_NO, EXAM_NAME, SUBJECT, MARKS
            FROM marks
            WHERE CLASS = %s AND SECTION = %s
            """,
            (class_name, section_name),
        )
        mark_rows = cursor.fetchall()

        for row in mark_rows:
            roll_number = row[0]
            exam_name = row[1]
            subject_name = row[2]
            mark = float(row[3])

            if roll_number in students_by_roll:
                student = students_by_roll[roll_number]

                if exam_name not in student["exams"]:
                    student["exams"][exam_name] = {}

                student["exams"][exam_name][subject_name] = mark

        return students

    except sql.Error as error:
        messagebox.showerror("Database Error", str(error))
        return []

    finally:
        if cursor is not None:
            cursor.close()
        if conn is not None and conn.is_connected():
            conn.close()

def open_add_student(root):
    add_student(root, save_student)


def open_search_student(root):
    search_student(root, find_student)


def open_add_exam(root):
    add_exam(root, get_students, save_marks)


def open_merit_list(root):
    class_section_map = get_class_section_map()
    merit_list(
        root,
        class_section_map,
        get_exams,
        get_students,
    )


if __name__ == "__main__":
    try:
        setup_database()
    except sql.Error as error:
        messagebox.showerror(
            "MySQL Connection Error",
            "Could not connect to MySQL. Check that MySQL Server is running "
            "and that the username and password are correct.\n\n"
            + str(error),
        )
        sys.exit()

    main_menu = []
    main_menu.append(("Add Student", open_add_student))
    main_menu.append(("Search Student", open_search_student))
    main_menu.append(("Add New Exam", open_add_exam))
    main_menu.append(("Class-wise Merit List", open_merit_list))

    application = build_main_window(
        "ACADEMIC RECORD MANAGEMENT SYSTEM",
        main_menu,
    )

    application.mainloop()