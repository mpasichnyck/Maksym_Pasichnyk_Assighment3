employees = [
    {"name": "Олена", "department": "Marketing", "salary": 25000},
    {"name": "Ігор", "department": "IT", "salary": 55000},
    {"name": "Наталія", "department": "Marketing", "salary": 28000},
    {"name": "Олег", "department": "HR", "salary": 22000},
    {"name": "Андрій", "department": "IT", "salary": 48000},
    {"name": "Марія", "department": "IT", "salary": 52000},
    {"name": "Давід", "department": "Marketing", "salary": 22015}

]

def get_department_stats(employee_list , target_dept: str):
    employee_list_target=[]
    employee_salaries=[]
    for employee in employee_list:
        if employee["department"]==target_dept:
            employee_salaries.append(employee["salary"])
            employee_list_target.append(employee["name"])
    average_salaries=round((sum(employee_salaries)/len(employee_list_target)),2)
    top_earner_salary=max(employee_salaries)
    for employee in employee_list:
        if employee["salary"]==top_earner_salary and employee["name"] in employee_list_target:
            top_earner=employee["name"]
    return {"department": target_dept, "average_salary": average_salaries, "top_earner": top_earner, "count": len(employee_list_target)}
print(get_department_stats(employees, "IT"))
print(get_department_stats(employees, "Marketing"))