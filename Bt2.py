class NetflixAccount:
    # 1. Class Attributes
    platform_name = "Netflix"
    max_profiles = 5

    # 2. Instance Attributes & Initialization
    def __init__(self, email):
        self.email = email
        self.__password = ""  # Thuộc tính private (Name mangling)
        self.__plan = "Basic"  # Thuộc tính private, mặc định ban đầu là Basic
        self.profiles = []  # Danh sách lưu tên người xem

    # 3. Tính Đóng Gói (@property & setter)
    @property
    def password(self):
        """Getter cho password - Trả về chuỗi ẩn danh bảo mật"""
        return "********"

    @password.setter
    def password(self, new_password):
        """Setter cho password - Kiểm tra độ dài mật khẩu khi thiết lập"""
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        """Getter cho plan - Chỉ cho phép đọc (Read-only), không có setter"""
        return self.__plan

    # 4. Class Method & Static Method
    @staticmethod
    def validate_email(email):
        """Static Method: Kiểm tra định dạng email hợp lệ chứa '@' và '.'"""
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        """Class Method: Thay đổi giới hạn profile áp dụng trên toàn hệ thống"""
        cls.max_profiles = new_limit

    # 5. Instance Methods
    def add_profile(self, profile_name):
        """Thêm người xem vào tài khoản (Kiểm tra bẫy vượt quá giới hạn)"""
        # Bẫy 3 — Vượt quá giới hạn Profile
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này.")
            return
        
        self.profiles.append(profile_name)
        print(f"Đã thêm người xem: '{profile_name}' thành công.")

    def upgrade_plan(self, new_plan):
        """Phương thức duy nhất hợp lệ để cập nhật gói cước tài khoản"""
        valid_plans = ["Basic", "Standard", "Premium"]
        if new_plan in valid_plans:
            self.__plan = new_plan
            print(f"Nâng cấp gói cước thành công! Gói hiện tại: {self.__plan}")
        else:
            print("Gói cước không hợp lệ. Vui lòng chọn: Basic, Standard hoặc Premium.")

    def display_info(self):
        """Hiển thị thông tin tổng quan của tài khoản hiện tại"""
        print(f"Nền tảng: {NetflixAccount.platform_name}")
        print(f"Email tài khoản: {self.email}")
        print(f"Mật khẩu: {self.password}")  # Gọi qua property để lấy chuỗi bảo mật
        print(f"Gói dịch vụ: {self.plan}")
        print(f"Danh sách người xem (Profiles): {self.profiles}")


def main():
    current_account = None

    while True:
        print("\n===== NETFLIX ACCOUNT MANAGER =====")
        print("1. Đăng ký tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Thêm người xem")
        print("4. Nâng cấp gói cước")
        print("5. Cập nhật chính sách Netflix (Admin Only)")
        print("6. Thoát chương trình")
        print("===================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        # CHỨC NĂNG 1: ĐĂNG KÝ TÀI KHOẢN MỚI
        if choice == "1":
            print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
            email = input("Nhập Email: ").strip()
            
            # Bẫy 1 — Kiểm tra email sai định dạng bằng Static Method
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'.")
                continue

            password = input("Nhập Mật khẩu (tối thiểu 6 ký tự): ")
            
            # Khởi tạo đối tượng tài khoản tạm thời
            temp_account = NetflixAccount(email)
            
            # Bẫy 2 — Kiểm tra lỗi bảo mật mật khẩu qua cấu trúc try...except
            try:
                temp_account.password = password  # Kích hoạt setter kiểm tra lỗi
                current_account = temp_account  # Đăng ký thành công, gán vào current_account
                print("Đăng ký tài khoản Netflix thành công!")
            except ValueError as e:
                print(f"Lỗi: {e} (Mật khẩu phải có độ dài từ 6 ký tự trở lên). Vui lòng thử lại!")

        # BẪY 4 — THAO TÁC KHI CHƯA ĐĂNG NHẬP / ĐĂNG KÝ
        elif choice in ["2", "3", "4"] and current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1).")

        # CHỨC NĂNG 2: XEM THÔNG TIN TÀI KHOẢN
        elif choice == "2":
            print("\n--- THÔNG TIN TÀI KHOẢN ---")
            current_account.display_info()

        # CHỨC NĂNG 3: THÊM NGƯỜI XEM
        elif choice == "3":
            print("\n--- THÊM NGƯỜI XEM (PROFILES) ---")
            print(f"Giới hạn profile hiện tại của hệ thống: {NetflixAccount.max_profiles}")
            profile_name = input("Nhập tên người xem mới: ").strip()
            if profile_name == "":
                print("Tên người xem không được để trống.")
            else:
                current_account.add_profile(profile_name)

        # CHỨC NĂNG 4: NÂNGCẤP GÓI CƯỚC
        elif choice == "4":
            print("\n--- NÂNGCẤP GÓI CƯỚC ---")
            print("Các gói cước hiện có: Basic, Standard, Premium")
            new_plan = input("Nhập tên gói cước bạn chọn: ").strip()
            current_account.upgrade_plan(new_plan)

        # CHỨC NĂNG 5: CẬP NHẬT CHÍNH SÁCH NETFLIX
        elif choice == "5":
            print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX (ADMIN ONLY) ---")
            try:
                new_limit = int(input("Nhập số lượng Profile tối đa mới cho hệ thống: ").strip())
                if new_limit <= 0:
                    print("Số lượng giới hạn phải lớn hơn 0.")
                    continue
                
                # Gọi Class Method để cập nhật chính sách toàn cầu
                NetflixAccount.update_max_profiles(new_limit)
                print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}.")
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")

        # CHỨC NĂNG 6: THOÁT CHƯƠNG TRÌNH
        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống Netflix Account Manager!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6.")


if __name__ == "__main__":
    main()