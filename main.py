import numpy as np

data_type = [('name', 'S15'), ('class', int), ('height', float)]
students_details = [('lames', 78, 55.5), ('fame', 102, 8.5),('pain', 20, 67.10), ('lane', 102, 75.11)]

# create a structured array
students = np.array(students_details, dtype=data_type)   
print("Original array:")
print(students)
print("Sort by class")
print(np.sort(students, order='class'))