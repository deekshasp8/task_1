def adult_students(students) -> list:
    names = []
    for student in students: # go through the list one by one
        if student["age"] > 18: # condition to check the age is greater than 18
            names.append(student["name"]) # if true add it to list
    return names
    
students = [
    {"name":"joe","age":7},
    {"name":"deeksha","age":20},
    {"name":"deepu","age":22},
    {"name":"pal","age":18},
]           # simple test case 


print(adult_students(students))