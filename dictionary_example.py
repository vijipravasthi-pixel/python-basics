def student_info(student):
       print("Name:", student ["name"])
       print("Age:", student ["age"])
       print("Marks:", student ["marks"])
       average = sum(student ["marks"]) /              len(student ["marks"])
       print("Average marks:", average)
student1= {"name": "Viji", "age": 18,  "marks": [80, 90, 95]}
student_info(student1)
