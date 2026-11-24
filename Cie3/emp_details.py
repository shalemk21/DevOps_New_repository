emp_name=input("Enter Employee Name:")
emp_dep=input("Enter Employee Department:")
location=input("Enter the location:")
basic=input("Enter Basic:")

hra=(15*basic)/100
da=(9*basic)/100
gross=hra+da+basic
print("Employee Details")
print("-----------------")
print(f"Name: {emp_name}\nDepartment: {emp_dep}\nLocation: {location}\nBasic: {basic}\nHRA: {hra}\nDA: {da}\nGross Salary: {gross}")