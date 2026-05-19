#phân tích và thiết kế giải pháp

# input
# yêu cầu đầu vào 
# mã nhân viên dùng string
# họ và tên nhân viên dùng string
# phòng ban công tác dùng string

#output
# in ra phiếu hồ sơ điện tử gồm
# mã nhân viên
# họ và tên nhân viên
# phòng ban công tác 

# đề xuất giải pháp
# dùng vòng lặp for để nhập thông tin trên
# kiểm tra dữ liệu đầu vào
#     nếu mã hoặc tên để trống thì báo lỗi
#     nếu mã hoặc tên để khoảng trắng thì báo lỗi 
# nếu mắc 1 trong 2 lỗi thì sẽ k in ra phiếu mà sẽ in ra cảnh báo 

# thiết kế thuật toán 
# mô tả luồng chương trình
# khi bắt đầu chương trình
# vòng for chạy để nhập 3 thông tin đầu vào
#     nếu mã nhân viên rỗng
#     hoặc họ tên rỗng
#     hoặc mã nhân viên có khoảng trắng
#     hoặc họ tên có khoảng trắng
# thì sẽ in ra cảnh báo 
# ngược lại nếu tất cả dữ liệu đầu vào hợp lệ thì in ra phiếu hồ sơ điện tử

#code

for i in range(1, 4):
    employee_id = input("Nhập mã nhân viên: ")
    employee_name = input("Nhập tên nhân viên: ")
    department = input("Nhập phòng ban: ")

    if employee_id == "" or employee_id == " " or employee_name == "" or employee_name == " ":

        print("Dữ liệu không hợp lệ!")

    else:

        print("\nPHIẾU HỒ SƠ NHÂN VIÊN")
        print("Mã nhân viên :", employee_id)
        print("Họ và tên    :", employee_name)
        print("Phòng ban    :", department)

print("Đã nhập xong dữ liệu cho 3 nhân viên")