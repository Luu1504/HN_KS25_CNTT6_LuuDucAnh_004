import sys

def check_empty(text_input):
    return not text_input.strip()

class Order:
    def __init__(self, id, customer_name, product_name, unit_price, quantity, shipping_fee, voucher):
        self.__id = id
        self.customer_name = customer_name
        self.product_name = product_name
        self.unit_price = unit_price
        self.quantity = quantity
        self.shipping_fee = shipping_fee
        self.voucher = voucher

        self.__total_amount = 0
        self.__order_type = ""

        self.calculate_total_amount()
        self.classify_order()

    @property
    def id(self):
        return self.__id
    
    @property
    def total_amount(self):
        return self.__total_amount
    
    @property
    def order_type(self):
        return self.__order_type
    
    def calculate_total_amount(self):
        total = (self.unit_price * self.quantity) + self.shipping_fee - self.voucher
        if total < 0:
            self.__total_amount = 0
        else:
            self.__total_amount = total

    def classify_order(self):
        if self.__total_amount < 500000:
            self.__order_type = "Nhỏ"
        elif 500000 <= self.__total_amount < 2000000:
            self.__order_type = "Trung bình"
        elif 2000000 <= self.__total_amount < 10000000:
            self.__order_type = "Lớn"
        else:
            self.__order_type = "VIP"

    def update_info(self, unit_price, quantity, shipping_fee, voucher):
        self.unit_price = unit_price
        self.quantity = quantity
        self.shipping_fee = shipping_fee
        self.voucher = voucher
        self.calculate_total_amount()
        self.classify_order()


class OrderManager:
    def __init__(self):
        self.orders = []

    def duplicate(self, id_input):
        for index, order in enumerate(self.orders):
            if order.id == id_input:
                return index
        return -1

    def add_order(self):
        new_order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if check_empty(new_order_id):
            print("Mã đơn hàng không được để trống!")
            return
        
        if self.duplicate(new_order_id) != -1:
            print("Mã đơn hàng đã tồn tại!")
            return
        
        new_order_customer_name = input("Nhập tên khách hàng: ").strip().title()
        if check_empty(new_order_customer_name):
            print("Tên khách hàng không được bỏ trống!")
            return
        
        new_order_product_name = input("Nhập tên sản phẩm: ").strip().title()
        if check_empty(new_order_product_name):
            print("Tên sản phẩm không được bỏ trống!")
            return

        try:
            new_order_price = int(input("Nhập giá đơn hàng: ").strip())
            if new_order_price < 0:
                print("Đơn giá phải lớn hơn hoặc bằng 0!")
                return
        except ValueError:
            print("Giá trị đơn hàng lỗi!")
            return
        
        try:
            new_order_quantity = int(input("Nhập số lượng đơn hàng: ").strip())
            if new_order_quantity < 1 or new_order_quantity > 1000:
                print("Số lượng phải là số nguyên từ 1 - 1000!")
                return
        except ValueError:
            print("Số lượng đơn hàng lỗi!")
            return
        
        try:
            new_order_shipping_fee = int(input("Nhập phí vận chuyển: ").strip())
            if new_order_shipping_fee < 0:
                print("Phí vận chuyển phải lớn hơn hoặc bằng 0!")
                return
        except ValueError:
            print("Phí vận chuyển đơn hàng lỗi!")
            return

        try:
            new_order_voucher = int(input("Nhập voucher: ").strip())
            if new_order_voucher < 0:
                print("Voucher phải lớn hơn hoặc bằng 0!")
                return
        except ValueError:
            print("Voucher đơn hàng lỗi!")
            return

        new_order = Order(new_order_id, new_order_customer_name, new_order_product_name, new_order_price, new_order_quantity, new_order_shipping_fee, new_order_voucher)
        self.orders.append(new_order)
        print("Đã thêm đơn hàng thành công!")
        
    def show_all(self):
        if not self.orders:
            print("Danh sách đơn hàng hiện đang trống!")
            return
        
        print(f"{'Mã ĐH':<8} | {'Khách hàng':<20} | {'Sản phẩm':<20} | {'Đơn giá':<10} | {'SL':<4} | {'Phí ship':<10} | {'Voucher':<9} | {'Tổng tiền':<12} | {'Loại'}")
        print("-" * 125)
        for order in self.orders:
            print(f"{order.id:<8} | {order.customer_name:<20} | {order.product_name:<20} | {order.unit_price:<10,.0f} | {order.quantity:<4} | {order.shipping_fee:<10,.0f} | {order.voucher:<9,.0f} | {order.total_amount:<12,.0f} | {order.order_type}")
        print("-" * 125)

    def update_order(self):
        update_order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if check_empty(update_order_id):
            print("Mã đơn hàng không được để trống!")
            return
        
        index = self.duplicate(update_order_id)
        if index == -1:
            print("Không tìm thấy đơn hàng cần cập nhật!")
            return
        
        order = self.orders[index]
        

        try:
            update_order_price = int(input(f"Nhập đơn giá mới (hiện tại {order.unit_price}): ").strip())
            if update_order_price < 0:
                print("Đơn giá phải lớn hơn hoặc bằng 0!")
                return

            new_order_quantity = int(input(f"Nhập số lượng mới (hiện tại {order.quantity}): ").strip())
            if new_order_quantity < 1 or new_order_quantity > 1000:
                print("Số lượng phải từ 1 đến 1000!")
                return

            new_order_shipping_fee = int(input(f"Nhập phí vận chuyển mới (hiện tại {order.shipping_fee}): ").strip())
            if new_order_shipping_fee < 0:
                print("Phí vận chuyển phải lớn hơn hoặc bằng 0!")
                return

            new_order_voucher = int(input(f"Nhập voucher mới (hiện tại {order.voucher}): ").strip())
            if new_order_voucher < 0:
                print("Voucher phải lớn hơn hoặc bằng 0!")
                return

        except ValueError:
            print("Dữ liệu nhập vào không hợp lệ!")
            return

        order.update_info(update_order_price, new_order_quantity, new_order_shipping_fee, new_order_voucher)
        print("Cập nhật đơn hàng thành công!")

    def delete_order(self):
        delete_id = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
        index = self.duplicate(delete_id)
        
        if index == -1:
            print("Không tìm thấy đơn hàng cần xóa!")
            return
            
        confirm = input("Bạn có chắc muốn xóa đơn hàng này không? (Y/N): ").strip().lower()
        if confirm == 'y':
            del self.orders[index]
            print("Xóa đơn hàng thành công!")
        elif confirm == 'n':
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_order(self):
        keyword = input("Nhập từ khóa tìm kiếm (tên KH/tên SP): ").strip().lower()
        found = False
        
        print(f"{'Mã ĐH':<8} | {'Khách hàng':<20} | {'Sản phẩm':<20} | {'Đơn giá':<10} | {'SL':<4} | {'Phí ship':<10} | {'Voucher':<9} | {'Tổng tiền':<12} | {'Loại'}")
        print("-" * 125)
        
        for order in self.orders:
            if keyword in order.customer_name.lower() or keyword in order.product_name.lower():
                print(f"{order.id:<8} | {order.customer_name:<20} | {order.product_name:<20} | {order.unit_price:<10,.0f} | {order.quantity:<4} | {order.shipping_fee:<10,.0f} | {order.voucher:<9,.0f} | {order.total_amount:<12,.0f} | {order.order_type}")
                found = True
                
        print("-" * 125)
        
        if not found:
            print("Không tìm thấy đơn hàng phù hợp!")


def main():
    manager = OrderManager()
    
    check = True
    while check:
        menu = """
================ MENU ================
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Cập nhật đơn hàng
4. Xóa đơn hàng
5. Tìm kiếm đơn hàng
6. Thoát
====================================="""
        print(menu)

        try:
            choice = int(input("Nhập lựa chọn của bạn: ").strip())
        except ValueError:
            print("Lựa chọn không hợp lệ!")
            continue

        match choice:
            case 1:
                manager.show_all()
                print()
            case 2:
                manager.add_order()
                print()
            case 3:
                manager.update_order()
                print()
            case 4:
                manager.delete_order()
                print()
            case 5:
                manager.search_order()
                print()
            case 6:
                check = False
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý đơn hàng!")
            case _:
                print("Không có lựa chọn phù hợp!")

if __name__ == "__main__":
    main()