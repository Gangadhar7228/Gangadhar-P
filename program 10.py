#A.tuple operations
n=int(input("how many tuple element?"))
values=tuple(int(input(f"enter element {i+1}:"))for i in range(n))
print("tuple :",values)
print("maximum:",max(values))
print("minimum:",min(values))

item=int(input("enter an element to count:"))
print("count :",values.count(item))
item=int(input("enter an element to find index:"))
if item in values:
    print("element not found")
    
set1=set(map(int,input("enter set1 integers:").split()))
set2=set(map(int,input("enter set2 integers:").split()))
print("union :",set1|set2)
print("intersection:",set1 & set2)
print("difference(s1-s2):",set1-set2)
print("symmetric difference:",set1^set2)

employees={101,"asha",102,"ravi"}

emp_id=int(input("enter new employee ID:"))
employees[emp_id]=input("enter employee name:")

emp_id=int(input("enter new employee ID:"))
if emp_id in employees:
    employees[emp_id]=input("enter updated name:")
else:
    print("employee id not found")
    
emp_id=int(input("enter employee ID to delete : "))
if emp_id in employees:
    del employees[emp_id]
else:
    print("employee ID not found")
    
emp_id=int(input("enter employees ID to search:"))
if emp_id in employees:
    print("employee name:",employees[emp_id])
else:
    print("employee not found")
    
print("employee records:",employees)