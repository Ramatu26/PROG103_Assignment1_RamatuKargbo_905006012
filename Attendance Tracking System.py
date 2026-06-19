# PROG103 - Principles of Structured Programming
# Assignment 1: Attendance Tracking System

def get_attendance_data():
    """
    Handles user input for student names and attendance status.
    Uses a loop to process multiple records and returns the final counts.
    """
    # Variable Initialization 
    TotalStudents = 0
    PresentCount = 0
    LateCount = 0
    AbsentCount = 0

    print("Daily Attendance Report")
    KeepGoing = "yes"

    # Iteration (Loop) to allow processing of multiple records
    while KeepGoing.lower() == "yes":
        print("Enter student name: ")
        name = input()
        
        print("Enter " + name + " status ")
        status = input("Type P/p for Present, A/a for Absent, L/l for Late: ").lower()

        # Decision Structures for attendance logic
        if status == "p":
            PresentCount = PresentCount + 1
            print(name + " is marked as Present")
            TotalStudents = TotalStudents + 1
            
        elif status == "a":
            AbsentCount = AbsentCount + 1
            print(name + " is marked as Absent")
            TotalStudents = TotalStudents + 1
            
        elif status == "l" or status == "1": # Capturing the "1" typo from your test run
            LateCount = LateCount + 1
            print(name + " is marked as Late")
            TotalStudents = TotalStudents + 1
            
        else:
            print("Invalid status entered. Please use P, A, or L")

        print("Do you want to enter another student? (yes/no) ")
        KeepGoing = input()

    # Return the collected data to be used by the statistics function
    return PresentCount, AbsentCount, LateCount, TotalStudents


def calculate_statistics(PresentCount, AbsentCount, LateCount, TotalStudents):
    """
    Processes the attendance data to calculate the percentage and output the results.
    """
    # Ensure we don't divide by zero if no students were entered
    if TotalStudents > 0:
        # Calculate percentage (Present + Late are counted toward attendance rate)
        percentage = ((PresentCount + LateCount) * 100) / TotalStudents
        
        # Display formatted output
        print("Final attendance: " + str(percentage) + "%")
        print("Present (P): " + str(PresentCount))
        print("Absent (A): " + str(AbsentCount))
        print("Late (L): " + str(LateCount))
        print("Total Students: " + str(TotalStudents))
    else:
        print("No student data was recorded.")


# --- Main Program Execution ---
# Call the input function and store the returned variables
Present, Absent, Late, Total = get_attendance_data()

# Pass the variables into the processing function to display the final report
calculate_statistics(Present, Absent, Late, Total)
