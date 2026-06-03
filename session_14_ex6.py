grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def menu():
    """Hiển thị menu"""
    print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
    print("1. Xem bảng điểm học sinh")
    print("2. Thêm hồ sơ học sinh mới")
    print("3. Cập nhật điểm số")
    print("4. Xóa hồ sơ học sinh")
    print("5. Thoát chương trình")
    print("================================")


def display_grades():
    print("\n--- BẢNG ĐIỂM HỌC SINH ---")

    if len(grade_book) == 0:
        print("Bảng điểm học sinh đang trống.")
        return

    print("Mã SV | Tên Học Sinh | Điểm Toán | Điểm Anh | ĐTB")

    for student in grade_book:
        math_score = student["info"][0]
        english_score = student["info"][1]

        average = (math_score + english_score) / 2

        print(
            f"{student['id']} | "
            f"{student['name']} | "
            f"{math_score} | "
            f"{english_score} | "
            f"{average}"
        )


def add_student():
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip().upper()

        exist = False

        for student in grade_book:
            if student["id"] == student_id:
                exist = True
                break

        if exist:
            print(f"Mã học sinh {student_id} đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    while True:
        name = input("Nhập tên học sinh: ").strip().title().upper()
        if name == "":
            print("Tên học sinh không được để trống xin vui lòng nhập lại")
        else:
            break

    while True:
            math_score = float(input("Nhập điểm Toán: "))
            if math_score < 0 or math_score > 10:
                print("Điểm phải từ 0 đến 10, vui lòng nhập lại")
            else:
                break

    while True:
        try:
            english_score = float(input("Nhập điểm Anh: "))
            if english_score < 0 or english_score > 10:
                print("Điểm phải từ 0 đến 10, vui lòng nhập lại")
            else:
                break
        except:
            print("Điểm phải là số!")

    student = {
        "id": student_id,
        "name": name,
        "info": (math_score, english_score)
    }

    grade_book.append(student)
    print(f"Đã thêm học sinh {student_id} vào hệ thống")


def update_scores():
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()

    exist = False

    for student in grade_book:
        if student["id"] == student_id:
            exist = True

            while True:
                math_score = float(input("Nhập điểm Toán mới: "))
                if math_score < 0 or math_score > 10:
                    print("Điểm phải từ 0 đến 10!")
                else:
                    break

            while True:
                english_score = float(input("Nhập điểm Anh mới: "))
                if english_score < 0 or english_score > 10:
                    print("Điểm phải từ 0 đến 10!")
                else:
                    break

            student["info"] = (math_score, english_score)

            print(f"Cập nhật thành công cho học sinh {student_id}")
            break

    if not exist:
        print(f"Không tìm thấy học sinh {student_id}")


def delete_student():
    student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()

    exist = False

    for student in grade_book:
        if student["id"] == student_id:
            grade_book.remove(student)
            exist = True
            print(f"Đã xóa hồ sơ học sinh {student_id} khỏi hệ thống!")
            break

    if not exist:
        print(f"Không tìm thấy học sinh {student_id}")


while True:

    menu()

    choice = input("Chọn chức năng (1-5): ")

    match choice:
        case "1":
            display_grades()

        case "2":
            add_student()

        case "3":
            update_scores()

        case "4":
            delete_student()

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")