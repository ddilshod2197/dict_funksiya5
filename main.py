def filter_high_grades(d):
    return {k: v for k, v in d.items() if v > 80}

def sum_high_grades(d):
    filtered = filter_high_grades(d)
    return sum(filtered.values())

grades = {'Ali': 85, 'Vali': 92, 'Sardor': 78}
print(filter_high_grades(grades))   # {'Ali': 85, 'Vali': 92}
print(sum_high_grades(grades))      # 177
