# # tuple (là một mảng nhưng ko thể thay đổi giá trị bên trong)
# score = [1, 2, 3, 4]
# tuple =( 1, 2, 3, 4) # đổi dấu [] thành () còn lại sử dụng giống list

# print(tuple[1])
# print(tuple[1:3]) #[start:end] nhưng ko lấy end

# # dictionary (kiểu dữ liệu lưu trữ các cặp khóa - giá trị)
# # Khai báo
# student = {
#     'name':"Vy",
#     'age':16,
#     'subject':"music",
#     'scores':[10, 9, 8]
# }

# students = {
#     'HS01' : {
#         'name':"Vy",
#         'age':16,
#         'subject':"music"
#     },
#     'HS02' : {
#         'name':"Bảo",
#         'age':16,
#         'subject':"music"
#     }
# }

# print(students['HS01']['name'])
# students['HS03'] = {
#     'name':'An',
#     'age': 20
# }
# students['HS01']['score'].append(10)

# # Truy cập
# print(student)
# print(student['name'])
# print(student['age'])

# # Thêm phần tử
# student['school'] = 'Ngô Quyền'
# print(student)
# print(student['school'])

# # Sửa phần tử đã tồn tại
# student['age'] = 20
# print(student['age'])

# # Xóa phần tử đã tồn tại
# del student['age']
# print(student)

# # Vòng lặp
# for a in student:
#     print(a, ":", student[a])

# if "name" in student:
#     print("Có tồn tại")
# else:
#     print("Không tồn tại")

# tuple = (1, 2, 3, 4, 5)
# print(tuple[0])
# print(tuple[-1])

# my_dic = {
#     'name':"Vy",
#     'age':"16",
#     'city':"Ho Chi Minh City",
# }
# print(my_dic['name'])
# my_dic['email'] = 'trieuvyngonguyen@gmail.com'
# my_dic['age'] = 20
# del my_dic['city']
# print(my_dic)

# my_class = {
#     'A': 8.5,
#     'B': 9,
#     'C': 7.5,
#     'D': 9.5,
# }
# for a in my_class:
#     print(a, ":", my_class[a])
# max_score = max(my_class.values())
# student1 ="" 
# for student, score in my_class.items():
#     if score == max_score:
#         student1 = student
#         break
# print("Học sinh có điểm cao nhất là", student1, "với", max_score, "điểm")

student = {
    'name':"Bảo",
    'age':18,
    'subject':'music',
    'scores':[10,9,8]
}
student['subject'] = 'Chinese'
if 'scores' not in student:
    print("Ko có đtb")
else:  
    avg = sum(student['scores'])  / len(student['scores'])
    hoc_luc = "Giỏi" if avg >= 8 else "Khá"
    print(f"ĐTB: {avg}, Xếp loại: {hoc_luc}, Môn học: {student['subject']}")
