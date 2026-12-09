#student registry (name, age, grade)
students = [
    ("Estefania", 20, 4.5),
    ("Carlos", 21, 3.8),
    ("Laura", 19, 4.2),
    ("Andrés", 22, 2.7),
    ("Sofía", 20, 4.8),
    ("Juan", 23, 3.5),
    ("María", 21, 4.0),
    ("Pedro", 20, 2.9),
]

#show student information
print("== STUDENT INFORMATION ==")

for student in students:
    name = student[0]
    age = student[1]
    grade = student[2]
    print(f"{name} is {age} years old and got a grade of {grade}")


#student classification
print("\n== STUDENT CLASSIFICATION ==")

for student in students:
    name = student[0]
    grade = student[2]

    if grade >= 4.5:
        classification = "Excellent"
    elif grade >= 4.0:
        classification = "Good"
    elif grade >= 3.0:
        classification = "Acceptable"
    else:
        classification = "Failed"
    print(f"{name}: {classification}")

#general average
print("\n== GENERAL AVERAGE ==")
grades_sum = 0

for student in students:
    grades_sum += student[2]

average = grades_sum / len(students)
print(f"The general average is: {average:.2f}")

#student search
print("\n== STUDENT SEARCH ==")
search_name = input("Enter the name of the student to search for: ")

found = False

for student in students:
    if student[0].lower() == search_name.lower():
        found = True
        break

if found:
    print(f"Student {search_name} was found.")
else:
    print(f"No student named {search_name} was found.")

#dictionary of cities
print("\n===== STUDENT CITIES =====")
cities = {
    "Estefania": "Bogotá",
    "Carlos": "Medellín",
    "Laura": "Bogotá",
    "Andrés": "Cali",
    "Sofía": "Bogotá",
    "Juan": "Pereira",
    "María": "Medellín",
    "Pedro": "Cali",
}

for name, city in cities.items():
    print(f"{name} lives in {city}")

#number of students per city
print("\n== STUDENTS PER CITY ==")
students_per_city = {}

for city in cities.values():
    if city in students_per_city:
        students_per_city[city] += 1
    else:
        students_per_city[city] = 1
print(students_per_city)

#while loop
print("\n== NUMBER INPUT ==")
count = 0
total = 0

while True:
    number = float(input("Enter a number (0 to finish): "))

    if number == 0:
        break

    count += 1
    total += number

if count > 0:
    numbers_average = total / count
else:
    numbers_average = 0

print(f"Numbers entered: {count}")
print(f"Total sum: {total}")
print(f"Average: {numbers_average}")


#break and continue
print("\n== BREAK AND CONTINUE ==")

for number in range(1, 31):
    if number % 3 == 0:
        continue

    if number == 25:
        break
    print(number)
