class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    def earn_points(self, bill_amount):
        point = bill_amount // 10000
        self.__points += point

        if self.__points >= 100:
            self.__tier = "VIP"

        return point

    def redeem_points(self, points_to_use):
        if points_to_use <= 0:
            return False

        if points_to_use > self.__points:
            return False

        self.__points -= points_to_use

        discount = points_to_use * MemberCard.point_value_vnd

        return discount

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) != 4:
            return False

        if card_id[:2] != "RC":
            return False

        if not card_id[2:].isdigit():
            return False

        return True

cards_database = []

card1 = MemberCard("RC01", "Nguyen Van A")
card1.earn_points(1500000)

card2 = MemberCard("RC02", "Tran Thi B")
card2.earn_points(200000)

cards_database.append(card1)
cards_database.append(card2)

while True:
    print("""
===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)
6. Thoát chương trình
====================================================== 
""")

    choice = input("Chọn chức năng (1-6): ")

    if choice == "1":
        print("\nDANH SÁCH THẺ")
        if len(cards_database) == 0:
            print("Chưa có thẻ nào")
        
        else:
            for i in range(len(cards_database)):
                card = cards_database[i]
                print(
                    f"{i+1}. Mã: {card.card_id} | "
                    f"Tên: {card.name} | "
                    f"Điểm: {card.points} | "
                    f"Hạng: {card.tier}"
                )

    elif choice == "2":
        card_id = input("Nhập mã thẻ: ")
        exist = False

        for card in cards_database:
            if card.card_id == card_id:
                exist = True
                break

        if exist:
            print("Mã thẻ đã tồn tại!")
            continue

        if not MemberCard.is_valid_card_id(card_id):
            print("Mã thẻ không hợp lệ!")
            continue

        name = input("Nhập tên khách hàng: ").title()
        new_card = MemberCard(card_id, name)
        cards_database.append(new_card)

        print("Đăng ký thành công!")

    elif choice == "3":
        card_id = input("Nhập mã thẻ: ")
        found = None

        for card in cards_database:
            if card.card_id == card_id:
                found = card
                break

        if found is None:
            print("Không tìm thấy thẻ")
            continue

        bill = int(input("Nhập tổng tiền hóa đơn: "))
        point = found.earn_points(bill)

        print("Khách hàng:", found.name)
        print("Điểm được tích:", point)
        print("Tổng điểm:", found.points)
        print("Hạng thẻ:", found.tier)

    elif choice == "4":
        card_id = input("Nhập mã thẻ: ")
        found = None

        for card in cards_database:
            if card.card_id == card_id:
                found = card
                break

        if found is None:
            print("Không tìm thấy thẻ")
            continue

        use_point = int(input("Nhập số điểm muốn dùng: "))
        result = found.redeem_points(use_point)

        if result == False:
            print("Không thể đổi điểm!")
            print("Điểm hiện tại:", found.points)
        else:
            print("Đổi điểm thành công!")
            print("Giảm giá:", result, "VNĐ")
            print("Điểm còn lại:", found.points)

    elif choice == "5":
        print("Tỷ giá hiện tại:", MemberCard.point_value_vnd)
        new_value = int(input("Nhập tỷ giá mới: "))
        MemberCard.update_point_value(new_value)

        print("Cập nhật thành công!")
        print("Tỷ giá mới:", MemberCard.point_value_vnd)

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        break

    else:
        print("Lựa chọn không hợp lệ!")