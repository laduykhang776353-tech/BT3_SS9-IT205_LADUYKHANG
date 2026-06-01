note = ""
sender_phone = ""
receiver_phone = ""

while True:

    print("\n+=====================================================+")
    print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS |")
    print("+=====================================================+")
    print("| 1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê    |")
    print("| 2. Chuẩn hóa mã đơn hàng                            |")
    print("| 3. Ẩn số điện thoại khách hàng                      |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong ghi chú       |")
    print("| 5. Thoát chương trình                               |")
    print("+=====================================================+")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    match choice:
        case "1":

            sender_name = input("Nhập tên người gửi: ")
            sender_phone = input("Nhập SĐT người gửi: ")
            pickup_address = input("Nhập địa chỉ lấy hàng: ")

            receiver_name = input("Nhập tên người nhận: ")
            receiver_phone = input("Nhập SĐT người nhận: ")
            delivery_address = input("Nhập địa chỉ giao hàng: ")

            note = input("Nhập ghi chú giao hàng: ")

            if sender_name.strip() == "":
                print("Tên người gửi không được bỏ trống")
                continue

            if sender_phone.strip() == "":
                print("Số điện thoại người gửi không được bỏ trống")
                continue

            if pickup_address.strip() == "":
                print("Địa chỉ lấy hàng không được bỏ trống")
                continue

            if receiver_name.strip() == "":
                print("Tên người nhận không được bỏ trống")
                continue

            if receiver_phone.strip() == "":
                print("Số điện thoại người nhận không được bỏ trống")
                continue

            if delivery_address.strip() == "":
                print("Địa chỉ giao hàng không được bỏ trống")
                continue

            if note.strip() == "":
                print("Ghi chú giao hàng không được bỏ trống")
                continue

            sender_name = sender_name.strip().title()
            receiver_name = receiver_name.strip().title()

            pickup_address = " ".join(
                pickup_address.strip().split()
            )

            delivery_address = " ".join(
                delivery_address.strip().split()
            )

            note = note.strip()

            print("\n===== BÁO CÁO THỐNG KÊ =====")

            print("Tên người gửi:", sender_name)
            print("Tên người nhận:", receiver_name)

            print("Địa chỉ lấy hàng:", pickup_address)
            print("Địa chỉ giao hàng:", delivery_address)

            print("Ghi chú:", note)

            print("Độ dài ghi chú:", len(note))

            print("Số lượng từ:", len(note.split()))

            print("Ghi chú chữ thường:")
            print(note.lower())

            print("Ghi chú chữ hoa:")
            print(note.upper())
        case "2":

            order_code = input("Nhập mã đơn hàng: ")

            if order_code.strip() == "":
                print("Mã đơn hàng không được bỏ trống")
                continue

            original_code = order_code

            order_code = order_code.strip().upper()

            order_code = "-".join(order_code.split())

            if not order_code.startswith("GRAB-"):
                order_code = "GRAB-" + order_code

            print("Mã đơn hàng ban đầu:")
            print(original_code)

            print("Mã đơn hàng sau chuẩn hóa:")
            print(order_code)
        case "3":

            if sender_phone == "" or receiver_phone == "":
                print("Chưa có thông tin số điện thoại!")
                continue

            if not sender_phone.isdigit():
                print("Số điện thoại người gửi không hợp lệ")
                continue

            if len(sender_phone) != 10:
                print("Số điện thoại người gửi phải có đúng 10 ký tự")
                continue

            if not receiver_phone.isdigit():
                print("Số điện thoại người nhận không hợp lệ")
                continue

            if len(receiver_phone) != 10:
                print("Số điện thoại người nhận phải có đúng 10 ký tự")
                continue

            hidden_sender_phone = (
                sender_phone[:3]
                + "*" * 5
                + sender_phone[-2:]
            )

            hidden_receiver_phone = (
                receiver_phone[:3]
                + "*" * 5
                + receiver_phone[-2:]
            )

            print("SĐT người gửi:", hidden_sender_phone)
            print("SĐT người nhận:", hidden_receiver_phone)
        case "4":

            if note == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
                continue

            find_keyword = input(
                "Nhập từ khóa cần tìm: "
            )

            replace_keyword = input(
                "Nhập từ khóa thay thế: "
            )

            count = note.count(find_keyword)

            if count == 0:
                print("Không tìm thấy từ khóa!")
            else:
                note = note.replace(
                    find_keyword,
                    replace_keyword
                )

                print(
                    f"Số lần xuất hiện của từ khóa: {count}"
                )

                print("Ghi chú sau khi thay thế:")
                print(note)
        case "5":
            print("Thoát chương trình")
        case _:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập lại!"
            )