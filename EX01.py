students = []

def calculate_average(math, physics, chemistry):
    return round((math + physics + chemistry) / 3, 2)


def classify_student(avg):
    if avg < 5:
        return "Yeu"
    elif avg < 7:
        return "Trung Binh"
    elif avg < 8:
        return "Kha"
    else:
        return "Gioi"


def input_score(subject):
    while True:
        score = input(f"Nhap diem {subject}: ")

        if score.replace(".", "", 1).isdigit():
            score = float(score)

            if 0 <= score <= 10:
                return score
            else:
                print("Diem phai nam trong khoang 0 - 10")
        else:
            print("Diem khong hop le")


def display_students():
    if len(students) == 0:
        print("Danh sach sinh vien rong")
        return

    print(f"{'Ma SV':<10}{'Ho Ten':<25}{'Toan':<10}{'Ly':<10}{'Hoa':<10}{'DTB':<10}{'Xep Loai':<15}")

    for student in students:
        print(
            f"{student['id']:<10}"
            f"{student['name']:<25}"
            f"{student['math']:<10}"
            f"{student['physics']:<10}"
            f"{student['chemistry']:<10}"
            f"{student['average']:<10}"
            f"{student['rank']:<15}"
        )

def add_student():
    while True:
        student_id = input("Nhap ma sinh vien: ")
        if student_id.strip() == "":
            print("Ma sinh vien khong duoc de trong.")
            continue
        else:
            break
        
    while True:
        name = input("Nhap ho ten sinh vien: ")
        if name.strip() == "":
            print("Ho ten khong duoc de trong.")
            continue
        else:
            break
    
    math_score = input_score("Toan")
    physics_score = input_score("Ly")
    chemistry_score = input_score("Hoa")

    average_score = calculate_average(math_score, physics_score, chemistry_score)
    rank = classify_student(average_score)

    student_record = {
        "id": student_id,
        "name": name,
        "math": math_score,
        "physics": physics_score,
        "chemistry": chemistry_score,
        "average": average_score,
        "rank": rank
    }

    students.append(student_record)
    print("Da them sinh vien vao danh sach.")

def update_student():
    if len(students) == 0:
        print("Danh sach sinh vien rong")
        return

    student_id = input("Nhap ma sinh vien can cap nhat: ")
    for student in students:
        if student['id'] == student_id:
            print(f"Thong tin hien tai cua sinh vien {student['name']}:")
            print(f"Toan: {student['math']}, Ly: {student['physics']}, Hoa: {student['chemistry']}")

            math_score = input_score("Toan")
            physics_score = input_score("Ly")
            chemistry_score = input_score("Hoa")

            average_score = calculate_average(math_score, physics_score, chemistry_score)
            rank = classify_student(average_score)

            student['math'] = math_score
            student['physics'] = physics_score
            student['chemistry'] = chemistry_score
            student['average'] = average_score
            student['rank'] = rank

            print("Da cap nhat thong tin sinh vien.")
            return

    print("Khong tim thay sinh vien voi ma da nhap.")
def delete_student():
    if len(students) == 0:
        print("Danh sach sinh vien rong")
        return

    student_id = input("Nhap ma sinh vien can xoa: ")
    for i, student in enumerate(students):
        if student['id'] == student_id:
            del students[i]
            print("Da xoa sinh vien khoi danh sach.")
            return

    print("Khong tim thay sinh vien voi ma da nhap.")
    
def find_student():
    if len(students) == 0:
        print("Danh sach sinh vien rong")
        return
    choice = input("Nhap lua chon tim kiem (1: Ma SV, 2: Ho Ten): ")
    
    if choice == "1":
        student_id = input("Nhap ma sinh vien can tim: ")
        for student in students:
            if student['id'] == student_id:
                print(f"Thong tin cua sinh vien {student['name']}:")
                print(f"Ma SV: {student['id']}, Toan: {student['math']}, Ly: {student['physics']}, Hoa: {student['chemistry']}, DTB: {student['average']}, Xep Loai: {student['rank']}")
                return
            
    elif choice == "2":
        name = input("Nhap ho ten sinh vien can tim: ")
        for student in students:
            if student['name'].lower() == name.lower():
                print(f"Thong tin cua sinh vien {student['name']}:")
                print(f"Ma SV: {student['id']}, Toan: {student['math']}, Ly: {student['physics']}, Hoa: {student['chemistry']}, DTB: {student['average']}, Xep Loai: {student['rank']}")
                return

    print("Khong tim thay sinh vien voi ma hoac ten da nhap.")

while True:
    print("\n========== QUAN LY SINH VIEN ==========")
    print("1. Hien thi danh sach sinh vien")
    print("2. Them sinh vien")
    print("3. Cap nhat ket qua hoc tap")
    print("4. Xoa sinh vien")
    print("5. Tim kiem sinh vien")
    print("6. Thong ke diem trung binh")
    print("7. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        display_students()

    elif choice == "2":
        add_student()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        find_student()

    elif choice == "7":
        print("Thoat chuong trinh")
        break

    else:
        print("Lua chon khong hop le")