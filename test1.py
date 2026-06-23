from tabulate import tabulate
class Student:
    def __init__(self, student_id, name, theory_score, practice_score, assignment_score):
        self.id = student_id
        self.name = name
        self.theory_score = theory_score
        self.practice_score = practice_score
        self.assignment_score = assignment_score

        self.average_score = 0
        self.academic_type = ""

        self.calculate_average()
        self.classify_academic()

    def calculate_average(self):
        self.average_score = round(
            self.theory_score * 0.4 +
            self.practice_score * 0.4 +
            self.assignment_score * 0.2,
            2
        )
    def classify_academic(self):
        if self.average_score < 5:
            self.academic_type = "Yeu"
        elif self.average_score < 6.5:
            self.academic_type = "Trung binh"
        elif self.average_score < 8:
            self.academic_type = "Kha"
        else:
            self.academic_type = "Gioi"
class StudentManager:
    def __init__(self):
        self.students = []
    def find_by_id(self, student_id):
        for student in self.students:
            if student.id == student_id:
                return student
        return None
    def show_all(self):
        if not self.students:
            print("Danh sach sinh vien dang rong!")
            return
        data = []
        for student in self.students:
            data.append([
                student.id,
                student.name,
                student.theory_score,
                student.practice_score,
                student.assignment_score,
                student.average_score,
                student.academic_type
            ])
        headers = [
            "Ma SV",
            "Ho Ten",
            "Ly Thuyet",
            "Thuc Hanh",
            "Bai Tap",
            "Tong Ket",
            "Hoc Luc"
        ]
        print(tabulate(data, headers=headers, tablefmt="grid"))
    def add_student(self):
        print("\n--- THEM SINH VIEN MOI ---")
        while True:
            student_id = input("Nhap ma sinh vien: ").strip()

            if not student_id:
                print("Ma sinh vien khong duoc de trong!")
                continue
            if self.find_by_id(student_id):
                print("Ma sinh vien da ton tai!")
                continue
            break
        while True:
            name = input("Nhap ho ten sinh vien: ").strip()
            if not name:
                print("Ho ten khong duoc de trong!")
                continue

            break
        theory_score = input_score("Nhap diem ly thuyet: ")
        practice_score = input_score("Nhap diem thuc hanh: ")
        assignment_score = input_score("Nhap diem bai tap: ")
        student = Student(
            student_id,
            name,
            theory_score,
            practice_score,
            assignment_score
        )
        self.students.append(student)
        print("Them sinh vien thanh cong!")
    def update_student(self):
        print("\n--- CAP NHAT DIEM SINH VIEN ---")
        student_id = input("Nhap ma sinh vien: ").strip()
        student = self.find_by_id(student_id)
        if not student:
            print("Khong tim thay sinh vien can cap nhat!")
            return
        student.theory_score = input_score("Nhap diem ly thuyet moi: ")
        student.practice_score = input_score("Nhap diem thuc hanh moi: ")
        student.assignment_score = input_score("Nhap diem bai tap moi: ")
        student.calculate_average()
        student.classify_academic()
        print("Cap nhat diem sinh vien thanh cong!")
    def delete_student(self):
        print("\n--- XOA SINH VIEN ---")
        student_id = input("Nhap ma sinh vien can xoa: ").strip()
        student = self.find_by_id(student_id)
        if not student:
            print("Khong tim thay sinh vien can xoa!")
            return
        confirm = input(
            "Ban co chac muon xoa sinh vien nay khong? (Y/N): "
        ).strip()
        if confirm.lower() == "y":
            self.students.remove(student)
            print("Xoa sinh vien thanh cong!")
        elif confirm.lower() == "n":
            print("Da huy thao tac xoa!")
        else:
            print("Lua chon khong hop le!")
    def search_student(self):
        print("\n--- TIM KIEM SINH VIEN ---")
        keyword = input("Nhap tu khoa tim kiem: ").strip().lower()
        result = []
        for student in self.students:
            if keyword in student.name.lower():
                result.append([
                    student.id,
                    student.name,
                    student.theory_score,
                    student.practice_score,
                    student.assignment_score,
                    student.average_score,
                    student.academic_type
                ])
        if not result:
            print("Khong tim thay sinh vien phu hop!")
            return
        headers = [
            "Ma SV",
            "Ho Ten",
            "Ly Thuyet",
            "Thuc Hanh",
            "Bai Tap",
            "Tong Ket",
            "Hoc Luc"
        ]
        print(tabulate(result, headers=headers, tablefmt="grid"))
def input_score(message):
    while True:
        try:
            score = float(input(message))
            if 0 <= score <= 10:
                return score
            print("Diem phai nam trong khoang tu 0 den 10!")
        except ValueError:
            print("Vui long nhap dung dinh dang so!")


def display_menu():
    print("\n================ MENU ================")
    print("1. Hien thi danh sach sinh vien")
    print("2. Them sinh vien moi")
    print("3. Cap nhat diem sinh vien")
    print("4. Xoa sinh vien")
    print("5. Tim kiem sinh vien")
    print("6. Thoat")
    print("======================================")


def main():
    manager = StudentManager()

    while True:
        display_menu()

        choice = input("Nhap lua chon cua ban: ").strip()

        match choice:
            case "1":
                manager.show_all()

            case "2":
                manager.add_student()

            case "3":
                manager.update_student()

            case "4":
                manager.delete_student()

            case "5":
                manager.search_student()

            case "6":
                print(
                    "Cam on ban da su dung he thong quan ly sinh vien!"
                )
                break

            case _:
                print("Lua chon khong hop le!")


if __name__ == "__main__":
    main()