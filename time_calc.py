from datetime import datetime



def evaluate_flex_time(attendance_book):


    print("\n--- ĐÁNH GIÁ VI PHẠM ---")


    for emp in attendance_book:


        clock_in = emp["times"][0]
        clock_out = emp["times"][1]


        if clock_out is None:
            continue


        start = datetime.strptime(
            clock_in,
            "%H:%M"
        )


        end = datetime.strptime(
            clock_out,
            "%H:%M"
        )


        limit_time = datetime.strptime(
            "10:00",
            "%H:%M"
        )


        if start > limit_time:

            print(
                f"{emp['id']} - Vi phạm: "
                "Đến muộn quá 90 phút."
            )


        else:

            work_time = end - start


            hours = work_time.seconds / 3600


            if hours < 9:

                print(
                    f"{emp['id']} - Vi phạm: "
                    "Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ."
                )


            else:

                print(
                    f"{emp['id']} - Hợp lệ: "
                    "Hoàn thành ca làm việc."
                )