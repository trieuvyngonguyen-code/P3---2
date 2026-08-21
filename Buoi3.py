# student = {
#     'name':"Vy",
#     'age':16,
#     'subject':"music",
#     'scores':[10, 9, 8]
# }

# # for key in student.keys():
# #     print(key)

# # for value in student.values():
# #     print(value)

# for key, value in student.items():
#     print(f"{key}: {value}")

# import tkinter as tk

# # Tạo cửa sổ chính
# root = tk.Tk()
# root.title("Danh sách học sinh")
# root.geometry("300x300")

# # Tạo Listbox
# listbox = tk.Listbox(root, width=25, height=10)
# listbox.pack(pady=20)

# # Thêm dữ liệu mẫu vào Listbox
# ds_hoc_sinh = ["An", "Bình", "Chi", "Dũng", "Hà", "Lan"]

# for hoc_sinh in ds_hoc_sinh:
#     listbox.insert(tk.END, hoc_sinh)

# # Hàm xóa học sinh đang được chọn
# def ham_xoa():
#     listbox.delete(tk.ANCHOR)

# # Tạo nút bấm Xóa
# nut_xoa = tk.Button(root, text="Xóa", command=ham_xoa)
# nut_xoa.pack(pady=10)

# # Chạy chương trình
# root.mainloop()


# import tkinter as tk

# # 1.Kho dữ liệu (Backend)
# diem_thi = {'An': 9, 'Bình': 8, 'Cường': 10}

# # 2.Tạo giao diện (Frontend)
# root = tk.Tk()
# root.title('Quản lý điểm')
# listbox = tk.Listbox(root, width=30, height=10)
# listbox.pack(pady=20)

# # 3.Bắt cầu dữ liệu
# for ten, diem in diem_thi.items():
#     chuoi = f'Học sinh {ten}: {diem} điểm'
#     listbox.insert(tk.END, chuoi)

# # 4.Hàm xóa học sinh
# def xoa_hs():
#     listbox.delete(tk.ANCHOR)

# btn_xoa = tk.Button(root, text="Xóa học sinh", command=xoa_hs)
# btn_xoa.pack(pady=10)

# # 5.Hàm thêm học sinh
# them = tk.Entry(root)
# them.pack()

# def them_hs():
#     listbox.insert(tk.END, them.get())
#     them.delete(0, tk.END)

# tk.Button(root, text="Thêm học sinh", command=them_hs).pack()

# root.mainloop()

# COMBOBOX (kết hợp giữa Entry và Listbox)
# import tkinter as tk
# from tkinter import ttk # Bắt buộc phải có ttk cho Combobox

# root = tk.Tk()
# # 1.Tạo widget 
# combo = ttk.Combobox(root)
# # 2.Cung cấp dữ liệu (Values)
# combo['values'] = ['Lựa chọn A', 'Lựa chọn B', 'Lựa chọn C']
# # 3.Đặt giá trị mặc định hiển thị
# combo.current(0)
# combo.pack(pady=20)
# root.mainloop()

# F-STRINGS (chèn biến vào chuỗi)
# name = "Apple"
# price = 100
# # < 10 là căn trái, > 10 là căn phải, ^ 10 là căn giữa
# # 10 là độ rộng của trường
# print(f"{name:<10} |{price}")

# Data.split
data = "Apple,100,Red"
# split sẽ tách chuỗi thành một list dựa trên dấu phân cách được chỉ định (trong trường hợp này là dấu phẩy ',')
result = data.split(',')
print(result)

data = "Apple,100,Red"
name, price, color = data.split(',')
print(name)
print(price)
print(color)