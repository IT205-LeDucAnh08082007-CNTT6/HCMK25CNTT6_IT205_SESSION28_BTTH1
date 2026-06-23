class DeliveryOrder:
    def __init__(self, order_id, receiver_name, base_fee, distance, surcharge):
        self.order_id = order_id
        self.receiver_name = receiver_name
        self.base_fee = base_fee
        self.distance = distance
        self.surcharge = surcharge
        self.total_delivery_cost = 0
        self.delivery_status = ""

    
    def calculate_total_cost(self):
        self.total_delivery_cost = (self.base_fee * self.distance) + self.surcharge

    
    def classify_delivery_status(self):
        if self.total_delivery_cost < 100000:
            self.delivery_status = "Đơn hàng Tiêu chuẩn (Nội thành)"
        elif self.total_delivery_cost >= 100000 and self.total_delivery_cost < 300000:
            self.delivery_status = "Đơn hàng Cận tỉnh"
        elif self.total_delivery_cost >= 300000 and self.total_delivery_cost < 600000:
            self.delivery_status = "Đơn hàng Đường dài (Cần giám sát)"
        else:
            self.delivery_status = "Đơn hàng Đặc biệt (Ưu tiên cao - Rủi ro cao)"

    @staticmethod
    def verify_str(prompt):
        while True:
            user_input = input(prompt).strip()
            if not user_input:
                print("Dữ liệu chưa được nhập. Vui lòng nhập!")
                continue
            return user_input
    
    @staticmethod
    def verify_number(prompt: str, input_type: str = "str"):
        while True:
            user_input = input(prompt).strip()
            if not user_input:
                print("Dữ liệu chưa được nhập. Vui lòng nhập!")
                continue
            try:
                value = int(user_input)
                if value <= 0:
                    print("Dữ liệu nhập vào không được âm. Vui lòng nhập lại!")
                    continue
                if input_type == "distance":
                    if not (value > 0 and value <= 5000):
                        print("Khoảng cách vận chuyển phải nằm trong khoảng 1 đến 5000")
                        continue
                return value
            except ValueError:
                print("Dữ liệu nhập vào không hợp lệ. Vui lòng nhập lại!")



class OrderManager:
    def __init__(self):
        self.orders: list[DeliveryOrder] = []

    def show_all_orders(self, list=None):
        if not self.orders:
            print("Chưa có đơn vận nào trong hệ thống!")
            return
        print("--- DANH SÁCH VẬN ĐƠN ---")
        print(f"{'Mã Đơn':<6} | {'Tên người nhận':<15} | {'Cước nền':<10} | {'Khoảng cách (km)':<16} | {'Phụ phí':<10} | {'Tổng chi phí':<15} | {'Trạng thái đơn'}")
        print("-" * 105)
        for order in self.orders:
            print(f"{order.order_id:<6} | {order.receiver_name:<15} | {order.base_fee:<10} | {order.distance:<16} | {order.surcharge:<10} | {order.total_delivery_cost:<15} | {order.delivery_status}")
        print("-" * 105)


    def add_order(self):
        while True:
            or_id = DeliveryOrder.verify_str("Nhập mã đơn vận chuyển: ").upper()
            for order in self.orders:
                if or_id == order.order_id:
                    print("Mã vận chuyển đã tồn tại. Vui lòng nhập lại!")
                    break
            else:
                break
        name = DeliveryOrder.verify_str("Nhập tên người nhận: ").title()
        fee = DeliveryOrder.verify_number("Nhập cước nền: ")
        distance = DeliveryOrder.verify_number("Nhập khoảng cách vận chuyển: ", "distance")
        charge_fee = DeliveryOrder.verify_number("Nhập phụ phí vận chuyển: ")

        new_order = DeliveryOrder(or_id, name, fee, distance, charge_fee)
        new_order.calculate_total_cost()
        new_order.classify_delivery_status()
        self.orders.append(new_order)

        print(f"Thêm mới đơn vận chuyển thành công với mã đơn: {or_id}")


    def update_order(self):
        update_id = DeliveryOrder.verify_str("Nhập mã đơn cần cập nhật: ").upper()
        for order in self.orders:
            if update_id == order.order_id:
                order.base_fee = DeliveryOrder.verify_number("Nhập cước phí nền mới: ")
                order.distance = DeliveryOrder.verify_number("Nhập khoảng cách vận chuyển mới: ","distance")
                order.surcharge = DeliveryOrder.verify_number("Nhập phụ phí vận chuyển mới: ")

                order.calculate_total_cost()
                order.classify_delivery_status()

                print(f"Đã cập nhật thông tin vận đơn của đơn hàng có mã {update_id} thành công!")
                break
        else:
            print(f"Không tìm thấy đơn vận với mã đơn {update_id}")


    def delete_order(self):
        del_id = DeliveryOrder.verify_str("Nhập mã đơn cần xóa: ").upper()
        for index, order in enumerate(self.orders):
            if del_id == order.order_id:
                confirm = input("Bạn có chắc muốn xóa vận đơn này khỏi hệ thống không? (Y/N): ").strip().upper()
                match confirm:
                    case "Y":
                        self.orders.pop(index)
                        print(f"Đã xóa đơn vận với mã đơn {del_id} thành công!")
                    case "N":
                        print("Đã hủy bỏ thao tác xóa đơn vận!")
                    case _:
                        print("Vui lòng chọn Y-y để xác nhận hoặc N-n để hủy bỏ thao tác xóa!")
                        continue
                break
        else:
            print(f"Không tìm thấy đơn vận với mã đơn {del_id}")

        
    def search_order(self):
        search_name = DeliveryOrder.verify_str("Nhập tên người nhận cần tìm: ").upper()
        search_list = []
        for order in self.orders:
            if search_name in order.receiver_name.upper():
                search_list.append(order)
        if not search_list:
            print(f"không có người nhận nào trùng khớp với tên {search_name}")
            return
        self.show_all_orders(search_list)

    

def menu():
    print("""
================ MENU ================
1. Hiển thị danh sách vận đơn trong hệ thống
2. Nhập vận đơn mới
3. Cập nhật thông tin vận đơn
4. Xóa vận đơn khỏi hệ thống
5. Tìm kiếm vận đơn theo tên người nhận
6. Thoát
=====================================

""")
    
def main():
    order_list = OrderManager()
    order_list.orders = [
        DeliveryOrder("OR001", "Tuấn Minh", 200000, 10, 9999),
        DeliveryOrder("OR002", "Tấn Tú", 500000, 50, 1111)
    ]
    while True:
        menu()
        choice = input("Chọn chức năng: ").strip()
        match choice:
            case "1":
                order_list.show_all_orders()
            case "2":
                order_list.add_order()
            case "3":
                order_list.update_order()
            case "4":
                order_list.delete_order()
            case "5":
                order_list.search_order()
            case "6":
                print("Thoát chương trình thành công!")
                break
            case _:
                print("Lựa chọn chức năng không hợp lệ. Vui lòng nhập lại!")
                continue

if __name__ == "__main__":
    main()