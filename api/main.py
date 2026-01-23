import os

def convert_to_grade(mark):
    try:
        if 75 <= mark <= 100:
            return 'A'
        elif 65 <= mark <= 74:
            return 'B'
        elif 50 <= mark <= 64:
            return 'C'
        elif 0 <= mark < 50:
            return 'F'
        else:
            return 'Invalid'  
    except Exception as e:
        print(f"Error in grade conversion: {e}")
        return 'Invalid'


def read_students(filename):
    students = []
    try:
        print(f"Reading from file: {os.path.abspath(filename)}")
        if not os.path.exists(filename):
            print("Error: File not found.")
            return students

        with open(filename, 'r') as file:
            lines = file.readlines()

            if not lines:
                print("Error: Input file is empty.")
                return students

            for line in lines:
                parts = line.strip().split(',')
                if len(parts) != 4:
                    print(f"Skipping invalid line: {line.strip()}")
                    continue

                sid, name, course, mark_str = parts
                try:
                    mark = int(mark_str)
                    if mark < 0 or mark > 100:
                        print(f"Invalid mark for {sid}: {mark}")
                        continue

                    students.append({
                        'id': sid,
                        'name': name,
                        'course': course,
                        'mark': mark,
                        'grade': convert_to_grade(mark)
                    })
                    print(f"Loaded student: {sid} - {name} - {mark}")

                except ValueError:
                    print(f"Invalid mark (not a number) for {sid}: {mark_str}")
    except Exception as e:
        print(f"Unexpected error while reading students: {e}")
    return students

def write_results(students, filename):
    try:
        with open(filename, 'w') as file:
            for s in students:
                file.write(f"{s['id']},{s['name']},{s['course']},{s['mark']},{s['grade']}\n")
        print(f"Results written to {filename}")
    except Exception as e:
        print(f"Error writing results: {e}")


def generate_report(students):
    try:
        if not students:
            print("No valid student data to process.")
            return

        marks = [s['mark'] for s in students]
        passed = len([m for m in marks if m >= 50])
        failed = len(marks) - passed

        print("\n--- Report ---")
        print(f"Total Students: {len(marks)}")
        print(f"Passed: {passed} ({(passed / len(marks)) * 100:.2f}%)")
        print(f"Failed: {failed} ({(failed / len(marks)) * 100:.2f}%)")
        print(f"Average Mark: {sum(marks) / len(marks):.2f}")
        print(f"Highest Mark: {max(marks)}")
        print(f"Lowest Mark: {min(marks)}")
    except Exception as e:
        print(f"Error generating report: {e}")


def recursive_search(students, student_id, index=0):
    try:
        if index >= len(students):
            return None
        if students[index]['id'] == student_id:
            return students[index]
        return recursive_search(students, student_id, index + 1)
    except Exception as e:
        print(f"Error during search: {e}")
        return None

def main():
    try:
        students = read_students("/home/uki-technology-school/Desktop/Python/Exam_Result_System/students.txt")
        if not students:
            return

        marks = [s['mark'] for s in students]
        passed = len([m for m in marks if m >= 50])
        failed = len(marks) - passed
        avg = sum(marks) / len(marks)
        highest = max(marks)
        lowest = min(marks)

        summary_lines = []
        summary_lines.append("\n--- Report ---")
        summary_lines.append(f"Total Students: {len(marks)}")
        summary_lines.append(f"Passed: {passed} ({(passed / len(marks)) * 100:.2f}%)")
        summary_lines.append(f"Failed: {failed} ({(failed / len(marks)) * 100:.2f}%)")
        summary_lines.append(f"Average Mark: {avg:.2f}")
        summary_lines.append(f"Highest Mark: {highest}")
        summary_lines.append(f"Lowest Mark: {lowest}")

        print("\nStudent Results:")
        for s in students:
            print(f"{s['id']},{s['name']},{s['course']},{s['mark']},{s['grade']}")
        for line in summary_lines:
            print(line)

        search_id = input("\nEnter Student ID to search: ").strip()
        result = recursive_search(students, search_id)

        if result:
            search_line = f"Found: {result['id']} - {result['name']} - {result['course']} - {result['mark']} - Grade {result['grade']}"
        else:
            search_line = "Student not found."

        print(search_line)

        with open("/home/uki-technology-school/Desktop/Python/Exam_Result_System/results.txt", "w") as f:
            for s in students:
                f.write(f"{s['id']},{s['name']},{s['course']},{s['mark']},{s['grade']}\n")
            for line in summary_lines:
                f.write(line + "\n")
            f.write(search_line + "\n")

        print("\n All output has been saved to results.txt")

    except Exception as e:
        print(f"Unexpected error in main program: {e}")


if __name__ == "__main__":
    main()
