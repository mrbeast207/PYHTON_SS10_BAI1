cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    print("\n" + "="*50)
    print("--- SHOPEE CART MANAGEMENT CLI ---")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("="*50)

    choice_input = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if not choice_input.isdigit():
        print(" Lỗi: Vui lòng nhập một số nguyên (không nhập chữ hoặc ký tự đặc biệt).")
        continue
        
    choice = int(choice_input)
    if choice < 1 or choice > 5:
        print(" Lỗi: Lựa chọn nằm ngoài phạm vi. Vui lòng chọn từ 1 đến 5.")
        continue

    if choice == 1:
        print("\n--- CHI TIẾT GIỎ HÀNG ---")
        if len(cart_items) == 0:
            print("Giỏ hàng của bạn đang trống.")
        else:
            print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Số lượng':<10} | {'Đơn giá (VND)':<15} | {'Thành tiền':<15}")
            print("-" * 85)
            
            total_quantity = 0
            total_amount = 0
            
            for item in cart_items:
                p_id, p_name, q_ty, price = item
                subtotal = q_ty * price
                total_quantity += q_ty
                total_amount += subtotal
                print(f"{p_id:<10} | {p_name:<25} | {q_ty:<10} | {price:<15,} | {subtotal:<15,}")
                
            print("-" * 85)
            print(f"Tổng số lượng tất cả sản phẩm: {total_quantity}")
            print(f" Tổng tiền toàn bộ giỏ hàng: {total_amount:,} VND")

    elif choice == 2:
        print("\n--- THÊM SẢN PHẨM MỚI / TĂNG SỐ LƯỢNG ---")
        p_id = input("Nhập mã sản phẩm: ").strip().upper()
        p_name = input("Nhập tên sản phẩm: ").strip()
        
        q_ty_input = input("Nhập số lượng: ").strip()
        price_input = input("Nhập đơn giá: ").strip()

        if not q_ty_input.isdigit() or not price_input.isdigit():
            print(" Lỗi: Thao tác thất bại. Số lượng và đơn giá phải là số nguyên dương!")
            continue
            
        q_ty = int(q_ty_input)
        price = int(price_input)

        if q_ty <= 0:
            print(" Lỗi: Thao tác thất bại. Số lượng thêm mới phải lớn hơn 0.")
            continue

        found = False
        for item in cart_items:
            if item[0] == p_id:
                item[2] += q_ty 
                found = True
                print(f" Mã sản phẩm '{p_id}' đã tồn tại. Cộng dồn số lượng thành công lên: {item[2]}")
                break

        if not found:
            cart_items.append([p_id, p_name, q_ty, price])
            print(f" Thêm mới sản phẩm '{p_id}' vào giỏ hàng thành công.")

    elif choice == 3:
        print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
        p_id = input("Nhập mã sản phẩm cần sửa: ").strip().upper()
        q_ty_input = input("Nhập số lượng mới: ").strip()

        if not q_ty_input.isdigit():
            print(" Lỗi: Số lượng mới phải là một số nguyên dương!")
            continue
            
        new_q_ty = int(q_ty_input)
        if new_q_ty <= 0:
            print(" Lỗi: Thao tác thất bại. Số lượng cập nhật phải lớn hơn 0.")
            continue

        found = False
        for item in cart_items:
            if item[0] == p_id:
                item[2] = new_q_ty
                found = True
                print(f" Cập nhật số lượng mới cho sản phẩm '{p_id}' thành công.")
                break
        
        if not found:
            print(" Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 4:
        print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
        p_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
        
        target_item = None
        for item in cart_items:
            if item[0] == p_id:
                target_item = item  
                break
        
        if target_item is not None:
            cart_items.remove(target_item)
            print(f" Đã xóa hoàn toàn sản phẩm '{p_id}' khỏi giỏ hàng.")
        else:
            print(" Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 5:
        print("\n Cảm ơn bạn đã sử dụng Shopee Cart Management CLI. Tạm biệt!")
        break