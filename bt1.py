account_name =""
video_title = ""
video_description = ""
video_hastag = ""
while True:
    check_decision = input("+========================================================+\n"
                      "|              HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK          |\n"
                      "+========================================================+\n"
                      "|        1. Nhập và phân tích thông tin video            |\n"
                      "|        2. Chuẩn hóa tên tài khoản                      |\n"
                      "|        3. Kiểm tra tính hợp lệ của hastag              |\n"
                      "|        4. Tìm kiếm và thay thế từ khóa trong mô tả     |\n"
                      "|        5. Thoát chương trình                           |\n"
                      "+========================================================+\n"
                      "> Mời bạn chọn chức năng(1-5): "
                      )
    if check_decision == "" or check_decision.isalpha():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
    else:
        decision = int(check_decision)
        match decision:
            case 1:
                while True:
                    account_name = input("Nhập tên tài khoản người đăng video: ").strip()
                    if account_name == "":
                        print("Tên tài khoản không được rỗng")
                    else:
                        break
                while True:
                    video_title = input("Nhập tiêu đề video: ").strip().title()
                    if account_name == "":
                        print("Tiêu đề không được rỗng")
                    else:
                        break
                video_description = input("Nhập mô tả cho video: ").strip()
                video_hastag = input("Nhập và danh sách các hastag của video (Cách nhau bởi dấu phẩy): ").strip()
                print("==== Phân tích thông tin video ====\n"
                    f"Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối: {account_name}\n"
                    f"Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {video_title}\n"
                    f"Mô tả sau khi loại bỏ khoảng trắng đầu và cuối: {video_description}\n"
                    f"Độ dài mô tả video: {len(video_description)}\n"
                    f"Số lượng từ trong mô tả video: {len(video_description.split(" "))}\n"
                    f"Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {video_hastag}\n"
                    f"Số lượng hashtag: {len(video_hastag.split(","))}\n"
                    f"Mô tả video được chuyển toàn bộ sang chữ thường: {video_description.lower()}\n"
                    f"Mô tả video được chuyển toàn bộ sang chữ hoa: {video_description.upper()}\n"
                    )
            case 2:
                print(f"Tên tài khoản ban đầu: {account_name}")
                print(f"Tên tài khoản sau khi được chuẩn hoá: {"@" + account_name[0:]}")
            case 3:
                while True:
                    check_hastag = input("Nhập vào 1 hastag để kiểm tra tính hợp lệ: ").strip()
                    if check_hastag == "":
                        print("Hashtag không được rỗng")
                    elif not check_hastag.startswith("#"):
                        print("Hashtag phải bắt đầu bằng ký tự #, Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
                    elif " " in check_hastag:
                        print("Hashtag không được chứa khoảng trắng")
                    elif len(check_hastag) < 2:
                        print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
                    else:
                        print("Hashtag hợp lệ")
                        video_hastag = video_hastag + "," + check_hastag
                        print("==== Phân tích thông tin video ====\n"
                    f"Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối: {account_name}\n"
                    f"Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {video_title}\n"
                    f"Mô tả sau khi loại bỏ khoảng trắng đầu và cuối: {video_description}\n"
                    f"Độ dài mô tả video: {len(video_description)}\n"
                    f"Số lượng từ trong mô tả video: {len(video_description.replace(" ",""))}\n"
                    f"Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {video_hastag}\n"
                    f"Số lượng hashtag: {len(video_hastag.split(","))}\n"
                    f"Mô tả video được chuyển toàn bộ sang chữ thường: {video_description.lower()}\n"
                    f"Mô tả video được chuyển toàn bộ sang chữ hoa: {video_description.upper()}\n"
                    )
                        break
            case 4:
                count = 0
                found = False
                while True:
                    find_keyword = input("Nhập vào từ khóa cần tìm: ").strip()
                    if find_keyword == "":
                        print("Không được để trống dữ liệu")
                    else:
                        break
                while True:
                    replace_keyword = input("Nhập vào từ khóa thay thế: ").strip()
                    if replace_keyword == "":
                        print("Không được để trống dữ liệu")
                    else:
                        break
                count = video_description.count(find_keyword)
                if count == 0:
                    print("Không tìm thấy từ khóa")
                else:
                    video_description = video_description.replace(find_keyword,replace_keyword)
                    print(f"Mô tả sau khi thay thế: {video_description}")
                    print(f"Số lần từ khóa cần tìm xuất hiện trong mô tả: {count}")
            case 5:
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")
'''
Các vấn đề và cách giải quyết:
    Bẫy 1 — Tên tài khoản TikTok rỗng
        sau khi dung strip cho biến lưu trữ tên tài khoản. dùng if-else để so biến với "" nếu rỗng thì cho người dùng nhập lại
    Bẫy 2 — Nhập mô tả video rỗng hoặc chỉ chứa khoảng trắng
        sau khi dung strip cho biến lưu trữ tên mô tả video. dùng if-else để so biến với "" nếu rỗng thì cho người dùng nhập lại
    Bẫy 3 — Nhập lựa chọn menu không hợp lệ
        sử dụng trường hợp case _ trong case- when để giải quyết vấn đề này
    Bẫy 4 — Nhập lựa chọn menu không phải là số
        Sử dụng isalpha kết hợp if-else 
'''