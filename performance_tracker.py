#3. performance_tracker.py

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)


def calculate_class_average(students_dict):
    averages = {}
    for name, marks in students_dict.items():
        student = Student(name, marks)
        averages[name] = round(student.calculate_average(), 2)
    return averages


def find_top_performer(averages):
    top_student = max(averages, key=averages.get)
    return top_student


if __name__ == "__main__":
    students = {
        "John": [85, 78, 92],
        "Alice": [88, 79, 95],
        "Bob": [70, 75, 80]
    }

    averages = calculate_class_average(students)
    top_performer = find_top_performer(averages)

    print("Average Marks:", averages)
    print("Top Performer:", top_performer)
