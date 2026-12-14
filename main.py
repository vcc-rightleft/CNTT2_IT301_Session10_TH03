def main():
    templates = make_templates()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        try:
            if choice == "1":
                for i, text in enumerate(templates, 1):
                    print(f"{i}. {text}")

            elif choice == "2":
                text = input("Mẫu in: ")
                add_template(templates, text)
                print(f"Đã thêm mẫu {len(templates)}.")

            elif choice == "3":
                print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")
                mode = input("Chọn cách kiểm tra: ").strip()

                if mode not in ("1", "2"):
                    print("Lựa chọn không hợp lệ.")
                    continue

                text = clean(input("Mẫu in: "))

                if mode == "1":
                    if is_balanced(text):
                        print("Hợp lệ")
                    else:
                        print("Không hợp lệ")

                elif mode == "2":
                    error = check_template(text)

                    if error is None:
                        print("Hợp lệ")
                    else:
                        print(error)

            elif choice == "4":
                print("Đã lưu các mẫu in. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            print(f"Lỗi: {error}")