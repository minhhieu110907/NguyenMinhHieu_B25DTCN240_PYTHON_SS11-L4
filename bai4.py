product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    choice = int(input(f"""
===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
Mời bạn nhập lựa chọn: 
"""))
    
    if choice not in [1,2,3,4,5]:
        print("Lựa chọn không hợp lệ! Mời bạn lựa chọn lại")
        continue

    if choice == 1:
        if product_list == []:
            print("Danh sách sản phẩm hiện đang trống.")

        else:
            print("Danh sách sản phẩm hiện tại: ")
            for i,product_detail in enumerate(product_list, start= 1):
                if product_detail["quantity"] > 5: 
                    status = "Còn hàng"
                elif product_detail["quantity"] <= 5:
                    status = "Sắp hết hàng"
                elif product_detail["quantity"] == 0:
                    status = "Hết hàng"
                print(f"{i}. Mã SP: {product_detail["product_id"]:<8} | Tên: {product_detail["product_name"]:<18} | Giá: {product_detail["price"]:<9} | Tồn kho: {product_detail["quantity"]:<5} | Đã bán: {product_detail["sold"]:<4} | Trạng thái: {status}")

    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        if product_id == "" :
            print("Mã sản phẩm không được trống!")
        else:
            for product_detail in product_list:
                if product_id == product_detail["product_id"]:
                    quantity = int(input("Nhập số lượng khách cần mua: "))
                    if quantity <= 0:
                        print("Số lượng không hợp lệ!")
                        break
                    
                    product_detail["quantity"] -= quantity
                    product_detail["sold"] += quantity

                    print("Số tiền khách hàng phải trả là: ",quantity * product_detail["price"])
                    break
            else:
                print("Không tìm thấy sản phẩm!")
                    
    elif choice == 3:
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        if product_id == "" :
            print("Mã sản phẩm không được trống!")
        else:
            for product_detail in product_list:
                if product_id == product_detail["product_id"]:
                    quantity = int(input("Nhập số lượng muốn thêm: "))
                    if quantity <= 0:
                        print("Số lượng không hợp lệ!")
                        break

                    product_detail["quantity"] += quantity
                    print("Đã cập nhật số lượng sản phẩm thành công!")
                    break


            else:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == 4:
        trending_products = []
        total_revenues = 0
        print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
        for i,product_detail in enumerate(product_list, start= 1):
                # Xử lý in báo cáo + doanh thu
                revenue = product_detail["sold"] * product_detail['price']
                total_revenues += revenue
                print(f"{i}. Tên: {product_detail["product_name"]:<18} | Đã bán: {product_detail["sold"]:<4} | Doanh thu: {revenue}")

                # Xử lý sản phẩm bán chạy nhất
                trending_products.append(product_detail["sold"])

        max_sold= max(trending_products)
        index_bestSeller_product = trending_products.index(max_sold)
        bestSeller_product = product_list[index_bestSeller_product]["product_name"]
        print(f"""
Tổng doanh thu: {total_revenues}
Sản phẩm bán chạy nhất: {bestSeller_product}
""")
    elif choice == 5:
        print("Thoát chương trình.")
        break