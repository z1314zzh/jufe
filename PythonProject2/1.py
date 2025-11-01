ages = [("a", 19), ("b", 20), ("c", 20), ("d", 19), ("e", 21), ("f", 19), ("g", 18),
        ("h", 19), ("i", 21), ("j", 21), ("k", 18), ("l", 19), ("m", 18), ("n", 21),
        ("o", 18), ("p", 19), ("q", 18), ("r", 19), ("s", 20), ("t", 19), ("u", 19),
        ("v", 20), ("w", 19), ("x", 20), ("y", 20), ("z", 19)]
def classify_students_by_age(age_data):
    age_groups = {}
    for name, age in age_data:
        if age not in age_groups:
            age_groups[age] = []
        age_groups[age].append(name)
    sorted_ages = sorted(age_groups.items(), key=lambda x: x[0], reverse=True)
    return sorted_ages
def print_age_groups(age_groups):
    print("学生按年龄分类结果（从大到小）：")
    print("=" * 30)
    for age, students in age_groups:
        print(f"年龄 {age} 岁: {students} (共{len(students)}人)")
print(" 使用普通字典：")
print("-" * 30)
age_groups1 = classify_students_by_age(ages)
print_age_groups(age_groups1)
print("\n" + "=" * 50)

