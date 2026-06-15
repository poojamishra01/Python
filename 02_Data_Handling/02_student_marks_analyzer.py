"""
 Challenge: Student Marks Analyzer

Create a Python program that allows a user to input student names along with their marks and then calculates useful statistics.

Your program should:
1. Let the user input multiple students with their marks (name + integer score).
2. After input is complete, display:
   - Average marks
   - Highest marks and student(s) who scored it
   - Lowest marks and student(s) who scored it
   - Total number of students

Bonus:
- Allow the user to enter all data first, then view the report
- Format output clearly in a report-style layout
- Prevent duplicate student names
"""

def collect_student_data():
   students = {}
   while True:
      name = input("Enter Student name or done to exit : ").strip()
      if name.lower() == "done":
         break 
      
      if name in students:
         print("Student already exist ")
         continue

      try:
         marks = float(input(f"Enter marks for {name}: "))
         students[name] = marks


      except ValueError:
         print("Invaid entry for marks")
   return students

def display_report(students):
   if not students:
      print("Student data missing !")

   marks = list(students.values())
   Average_mark = sum(marks) / len(marks)
   Max_marks = max(marks)
   Min_marks = min(marks)
   topper =[name for name , score in students.items() if score == Max_marks]
   lower = [name for name , score in students.items() if score == Min_marks]
   
   print("\n Student Marks Analyzer")
   print('*' * 50)
   print(f"Total number of students : {len(marks)}")
   print(f"Average mark : {Average_mark:0.2f}")
   print(f"Maximum mark : {Max_marks} by {''.join(topper)}")
   print(f"Minimum marks : {Min_marks} by {''.join(lower)}")
   print('*' * 50)
   
   print("\n detailed score card - ")
   for name, score in students.items():
      print(f"- name : {name} , marks : {score}")
   print('*' * 50)


def main():
   students = collect_student_data()
   display_report(students)



if __name__ == "__main__":
   main()

