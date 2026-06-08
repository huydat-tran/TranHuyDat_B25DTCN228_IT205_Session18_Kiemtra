student_list = [
    {
        "st_id": "SV001",
        "st_name": "Nguyen Van A",
        "scores": (8.5, 7.0, 9.0),
        "avg_score": 8.17,
        "rating": "Giỏi"
    }
]

def find_student_index(student_id: str):
    return next((i for i, student in enumerate(student_list) if student_id == student['st_id']), -1)

def ranking_students(avg_score: float):
    if avg_score < 5.0:
        return "Ngu"
    elif avg_score < 7.0:
        return "Trung bình"
    elif avg_score < 8.0:
        return "Khá"
    else:
        return "Giỏi"

def float_input(subject_name: str):
    while True:
        try:
            score = float(input(f"Nhập điểm môn {subject_name}: "))

            if score < 0 or score > 10:
                print("Điểm phải nằm từ 0 -> 10")
                continue
            return score
        except ValueError:
            print("Dữ liệu không hợp lệ")
            continue

def string_input(info: str):
    while True:
        text = input(f"Nhập {info} sinh viên: ").strip()

        if not text:
            print(f"{info.capitalize()} không được để trống")
            continue

        return text
    

def display_students(student_list:list):
    if not student_list:
        print("Danh sách hiện đang trống")
        return
    
    print("\n=== DANH SÁCH SINH VIÊN ===")
    print(f"{'Mã SV': <7} | {'Họ tên': <20} | {'Toán': <5} | {'Lý': <5} | {'Hóa': <5} | {'Điểm TB': <10} | {'Xếp loại'}")
    print("="*78)

    for student in student_list:
        math_score, physics_score, chemistry_score = student["scores"]

        print(f"{student['st_id']: <7} | {student['st_name']: <20} | {math_score: <5} | {physics_score: <5} | {chemistry_score: <5} | {student['avg_score']: <10.2f} |  {student['rating']}")
        print("-"*78)

def add_student():
    print("\n=== TIỆP NHẬN SINH VIÊN ===")
    while True:
        student_id = string_input("ID").upper()

        if find_student_index(student_id) != -1:
            print("Mã sinh viên đã tồn tại yêu cầu nhập mã khác")
            continue
        break

    student_name = string_input("tên").title()

    math_score = float_input("Toán")
    physics_score = float_input("Lý")
    chemistry_score = float_input("Hóa")

    avg_score = (math_score + physics_score + chemistry_score) / 3
    scores = (math_score, physics_score, chemistry_score)
    rating = ranking_students(avg_score)

    student_list.append({
        "st_id": student_id,
        "st_name": student_name,
        "scores": scores,
        "avg_score": avg_score,
        "rating": rating
    })

    print("Thêm sinh viên thành công")

def update_student():
    print("\n=== CẬP NHẬP SINH VIÊN ===")

    student_id = string_input("ID").upper()

    index = find_student_index(student_id)

    if index == -1:
        print("Không tìm thấy sinh viên")
        return
    
    new_math_score = float_input("Toán")
    new_physics_score = float_input("Lý")
    new_chemistry_score = float_input("Hóa")

    avg_score = (new_math_score + new_physics_score + new_chemistry_score) / 3
    new_rating = ranking_students(avg_score)

    student_list[index]['scores'] = (new_math_score, new_physics_score, new_chemistry_score)
    student_list[index]['avg_score'] = avg_score
    student_list[index]['rating'] = new_rating

    print("Cập nhập sinh viên thành công")

def remove_student():
    print("\n=== XÓA SINH VIÊN ===")

    student_id = string_input('ID').upper()

    index = find_student_index(student_id)

    if index == -1:
        print("Không tìm thấy sinh viên")
        return

    while True:
        confirm = input("Bạn có chắc muốn xóa? (yes/no): ").lower()

        if confirm == 'yes':
            student_list.pop(index)
            print("Đã xóa sinh viên thành công")
            return
        elif confirm == 'no':
            print("Đã hủy xóa sinh viên")
            return
        else:
            print("Lựa chọn sai")

def find_student():
    print("\n=== TÌM SINH VIÊN ===")
    print("1. Theo mã")
    print("2. Theo tên")
    choice = input("Lựa chọn của bạn: ")

    match choice:
        case '1':
            student_id = string_input("ID").upper()
            index = find_student_index(student_id)

            if index == -1:
                print("Không tìm thấy sinh viên")
            else:
                student = student_list[index]
                display_students([student])
        
        case '2':
            student_name = string_input("tên").lower()

            student = [s for s in student_list if student_name in s['st_name'].lower()]

            if not student:
                print("Không có sinh viên nào")
            else:
                display_students(student)
        
        case _:
            print("Lựa chọn không hợp lệ")

def main():
    while True:
        print("\n=== MENU CHỨC NĂNG ===")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Tiếp nhận sinh viên")
        print("3. Cập nhập kết quả học tập")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Thống kể điểm TB")
        print("7. Thoát")
        choice = input("Nhập lựa chọn của bạn: ")

        match choice:
            case '1':
                display_students(student_list)
            
            case '2':
                add_student()

            case '3':
                update_student()
            
            case '4':
                remove_student()
            
            case '5':
                find_student()

            case '7':
                print("Đang thoát chương trình")
                break
            
            case _:
                print("Lựa chọn sai yêu cầu chọn lại")

main()