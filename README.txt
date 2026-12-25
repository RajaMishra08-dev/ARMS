======================================================================
                  ACADEMIC RECORD MANAGEMENT SYSTEM
                             HOW TO USE
======================================================================

  CONTENTS
    [1] Requirements              [6] Entering Marks
    [2] Starting the Application  [7] Merit List
    [3] Adding a Student          [8] Database
    [4] Searching for a Student   [9] Keyboard Keys
    [5] Adding a New Exam         [10] Troubleshooting


[1] REQUIREMENTS
----------------------------------------------------------------------
  * Windows PC
  * MySQL Server installed and running on the same computer
  * MySQL user     : root
  * MySQL password : 123456


[2] STARTING THE APPLICATION
----------------------------------------------------------------------
  1. Make sure MySQL Server is running.
  2. Double-click the application file.
  3. The main window opens in full screen:

        +------------------------------+
        |     Add Student              |
        |     Search Student           |
        |     Add New Exam             |
        |     Class-wise Merit List    |
        |     Exit                     |
        +------------------------------+

  * Dark theme is used when Windows apps are set to dark mode.


[3] ADDING A STUDENT
----------------------------------------------------------------------
  1. Click "Add Student".
  2. Enter the roll number and name.
  3. Choose the class and section.
  4. Click "Save Student".

  * All fields are required.
  * Roll number: digits only, 1 to 127.
  * Name: up to 30 characters.
  * A roll number cannot repeat within the same class and section.
  * Classes 1-10  : sections A, B, C, D
  * Classes 11-12 : Science, Commerce, Humanities


[4] SEARCHING FOR A STUDENT
----------------------------------------------------------------------
  1. Click "Search Student".
  2. Choose the class and section.
  3. Enter a roll number, or leave it blank to list the whole class.
  4. Click "Search".

  * Searching by name is not available.


[5] ADDING A NEW EXAM
----------------------------------------------------------------------
  1. Click "Add New Exam".
  2. Choose the class and section.
  3. Type the exam name.
  4. Click "Enter". The marks entry screen opens.

  * Add the students of that class before adding an exam.


[6] ENTERING MARKS
----------------------------------------------------------------------
  Subjects: English, Maths, Physics, Chemistry, Biology, Computer

  1. Check the roll number and name shown at the top.
  2. Enter the marks for all six subjects.
  3. Click "Save & Next".
  4. Repeat until "All marks saved" appears.

  * Use whole numbers only, out of 100. The program does NOT stop
    you from entering more than 100, so check before saving.
  * !! Marks are stored only after the LAST student is saved.
    Closing the window earlier loses the entries.
  * Using an existing exam name replaces the old marks.


[7] MERIT LIST
----------------------------------------------------------------------
  1. Click "Class-wise Merit List".
  2. Choose the exam, class and section.
  3. Click "Enter".

  The table shows rank, roll number, name, subject marks, total
  and percentage.

  Ranking order:
     1st  Higher percentage
     2nd  Higher total
     3rd  Lower roll number


[8] DATABASE
----------------------------------------------------------------------
  * The database "school" is created automatically.
  * It stores students, exams and marks.


[9] KEYBOARD KEYS
----------------------------------------------------------------------
  Enter  ->  Same as the form's main button
  Esc    ->  Close the current window / leave full screen


[10] TROUBLESHOOTING
----------------------------------------------------------------------
  "MySQL Connection Error"
     -> Start MySQL Server. Check the username and password.

  "This roll number already exists"
     -> Use a different roll number.

  "No students in this class"
     -> Add students first.

  "Invalid marks for <subject>"
     -> Enter digits only (no blanks, decimals or minus signs).

======================================================================
                           END OF README
======================================================================
