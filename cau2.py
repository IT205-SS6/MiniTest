# câu 2: mini test
total_error_item = 0

while True: 
    input_error = 0
    input_error = int(input("Nhập số lượng hàng lỗi: "))
    if input_error != -1:
        total_error_item += input_error
    else:
        print(f"Tổng số hàng lỗi thu hồi trong ngày là: [{total_error_item}]")
        break

    