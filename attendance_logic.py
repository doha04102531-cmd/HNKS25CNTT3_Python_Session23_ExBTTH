def clock_in(attendance_book):

    emp_id = input("Nhập mã nhân viên: ")
    name = input("Nhập tên nhân viên: ")
    time_in = input("Nhập giờ vào (HH:MM): ")


    for emp in attendance_book:
        if emp["id"] == emp_id:
            print("Mã nhân viên đã tồn tại!")
            return


    new_employee = {
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    }


    attendance_book.append(new_employee)

    print(
        f"Thành công: Đã ghi nhận {emp_id} "
        f"chấm công vào lúc {time_in}!"
    )



def clock_out(attendance_book):

    emp_id = input("Nhập mã nhân viên: ")
    time_out = input("Nhập giờ ra (HH:MM): ")


    for emp in attendance_book:

        if emp["id"] == emp_id:


            old_time_in = emp["times"][0]


            new_tuple = (
                old_time_in,
                time_out
            )


            emp["times"] = new_tuple


            print(
                f"Đã ghi nhận {emp_id} "
                f"chấm công ra lúc {time_out}"
            )

            return


    print("Không tìm thấy nhân viên!")