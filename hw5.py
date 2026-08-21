## Bài tập 1: Quản lý Danh Sách Học Sinh 
# Yêu cầu: Tạo chương trình quản lý danh sách học sinh bằng List.
# Chức năng:
# Tạo danh sách gồm 5 học sinh.
# Thêm 1 học sinh mới bằng append().
# Chèn 1 học sinh vào vị trí bất kỳ bằng insert().
# Xóa 1 học sinh bằng del.
# In ra:
# Tổng số học sinh (len())
# Danh sách học sinh bằng vòng lặp for.

# students = ["An", "Bình", "Chi", "Dũng", "Hà"]
# students.append("Vy")
# students.insert(2, "Trúc")
# del students[4]
# print("Tổng số học sinh: ",len(students))
# print("Danh sách học sinh:")
# for student in students:
#     print(f"{student}")

## Bài tập 2: Từ Điển Quản Lý Điểm Số 
# Yêu cầu: Tạo chương trình quản lý điểm học sinh bằng Dictionary.
# Chức năng:
# Tạo dictionary lưu: tên học sinh → điểm.
# Thêm học sinh mới.
# Sửa điểm của một học sinh.
# Xóa một học sinh.
# Hiển thị:
# Danh sách tên (keys())
# Danh sách điểm (values())
# Cả tên và điểm (items())

# scores = {
#    "An": 8,
#    "Bình": 9,
#    "Chi": 10
# }
# scores["Dũng"] = 7
# scores["An"] = 9
# del scores["Bình"]
# print("Danh sách tên: ",list(scores.keys()))
# print("Danh sách điểm: ",list(scores.values()))
# print("Cả tên và điểm: ",list(scores.items()))

## Bài tập 3: Ứng dụng Tkinter Chọn Món Ăn 
# Yêu cầu: Tạo giao diện Tkinter có: Listbox, Combobox, Label hiển thị kết quả
# Chức năng:
# Hiển thị danh sách món ăn trong Listbox.
# Chọn loại nước uống bằng Combobox.
# Khi nhấn nút:
# Hiển thị:
# "Bạn đã chọn Pizza và Coca"
# Sử dụng f-string để hiển thị kết quả.

import tkinter as tk
import ttkbootstrap as ttk

def hien_thi():
    mon = listbox.get(listbox.curselection())
    nuoc = combobox.get()
    lbl.config(text=f"Bạn đã chọn {mon} và {nuoc}")

root = tk.Tk()

listbox = tk.Listbox(root, height=3)
for x in ["Pizza", "Hamburger", "Gà rán"]:
    listbox.insert(tk.END, x)
listbox.pack()

combobox = ttk.Combobox(root, values=["Coca", "Pepsi", "Cam ép"])
combobox.pack()

btn = ttk.Button(root, text="Chọn", command=hien_thi)
btn.pack()

lbl = ttk.Label(root, text="")
lbl.pack()

root.mainloop()
