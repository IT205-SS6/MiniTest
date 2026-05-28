# câu 3: mini test

ton_kho = 100

while True:
    export = int(input("Nhập số lượng muốn xuất: "))
    if export < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
        continue
    elif export > ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
        continue
    else:
        ton_kho = ton_kho - export
        print("Xuất kho thành công!")
        print(f"Tồn kho còn lại: [{ton_kho}]")
        break