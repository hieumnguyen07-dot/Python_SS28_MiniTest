import sys

class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        rev = (self.price * self.quantity_sold) - self.discount
        self.total_revenue = max(0, rev)

    def classify_revenue(self):
        if self.total_revenue < 5_000_000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20_000_000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50_000_000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"

class ProductManager:
    def __init__(self):
        self.products = [] 

    def add_product(self, product):
        self.products.append(product)

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        
        print(f"{'Mã SP'} | {'Tên'} | {'Giá'} | {'SL'} | {'CK'} | {'Doanh thu'} | {'Loại'}")
        for p in self.products:
            print(f"{p.id} | {p.name} | {p.price} | {p.quantity_sold} | {p.discount} | {p.total_revenue} | {p.revenue_type}")

    def find_by_id(self, id):
        for p in self.products:
            if p.id == id:
                return p
        return None

    def update_product(self, id, price, quantity, discount):
        p = self.find_by_id(id)
        if p:
            p.price = price
            p.quantity_sold = quantity
            p.discount = discount
            p.calculate_revenue()
            p.classify_revenue()
            return True
        return False

    def delete_product(self, id):
        p = self.find_by_id(id)
        if p:
            self.products.remove(p)
            return True
        return False

    def search_product(self, keyword):
        results = [p for p in self.products if keyword.lower() in p.name.lower()]
        return results

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return
        
        stats = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        for p in self.products:
            stats[p.revenue_type] += 1
            
        print("-----THỐNG KÊ DOANH THU-----")
        print(f"{'Phân loại'} | {'Số lượng SP'}")
        for k, v in stats.items():
            print(f"{k} | {v}")

def get_input(prompt, type_func):
    while True:
        try:
            val = type_func(input(prompt))
            return val
        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập lại!")

def main():
    manager = ProductManager()
    
    while True:
        print("================ MENU ================")
        print("1. Hiển thị danh sách sản phẩm")
        print("2. Thêm sản phẩm mới")
        print("3. Cập nhật sản phẩm")
        print("4. Xóa sản phẩm")
        print("5. Tìm kiếm sản phẩm")
        print("6. Thống kê doanh thu")
        print("7. Thoát")
        print("=====================================")

        choice = input("Nhập lựa chọn của bạn: ")

        if choice == '1':
            manager.show_all()
        
        elif choice == '2':
            id = input("Nhập mã sản phẩm: ").strip()
            if not id or manager.find_by_id(id):
                print("Mã sản phẩm không được rỗng hoặc bị trùng!")
                continue

            name = input("Nhập tên sản phẩm: ").strip()
            if not name:
                print("Tên sản phẩm không được rỗng!")
                continue

            price = get_input("Nhập giá bán: ", float)
            quantity = get_input("Nhập số lượng (0-10000): ", int)
            discount = get_input("Nhập giảm giá: ", float)
            
            if quantity < 0 or quantity > 10000:
                print("Số lượng phải từ 0 đến 10,000!")
                continue
                
            new_p = Product(id, name, price, quantity, discount)
            manager.add_product(new_p)
            
            print("Thêm sản phẩm thành công!")

        elif choice == '3':
            id = input("Nhập mã sản phẩm cần cập nhật: ")

            if manager.find_by_id(id):
                price = get_input("Giá mới: ", float)
                qty = get_input("Số lượng mới: ", int)
                discount = get_input("Giảm giá mới: ", float)
                manager.update_product(id, price, qty, discount)
                print("Cập nhật sản phẩm thành công!")
            else:
                print("Không tìm thấy sản phẩm cần cập nhật!")

        elif choice == '4':
            id = input("Nhập mã sản phẩm cần xóa: ")
            
            if manager.find_by_id(id):
                confirm = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ")
                if confirm.lower() == 'y':
                    manager.delete_product(id)
                    print("Xóa sản phẩm thành công!")
                else:
                    print("Đã hủy thao tác xóa!")
            else:
                print("Không tìm thấy sản phẩm cần xóa!")

        elif choice == '5':
            keyword = input("Nhập từ khóa tìm kiếm: ")
            results = manager.search_product(keyword)

            if results:
                for p in results:
                    print(f"- {p.name} (Mã: {p.id})")
            else:
                print("Không tìm thấy sản phẩm phù hợp!")


        elif choice == '6':
            manager.statistics()


        elif choice == '7':
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()