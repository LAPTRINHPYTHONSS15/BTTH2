# Biến toàn cục
atm_vault_balance = 50000000
user_account_balance = 10000000

def display_balances():
    """Hiển thị số dư tài khoản và ATM (để debug)."""
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")

def deposit_money(amount):
    """Nạp tiền vào tài khoản và vào máy ATM."""
    global atm_vault_balance, user_account_balance
    user_account_balance += amount
    atm_vault_balance += amount
    return True

def check_withdrawal_rules(amount):
    """Kiểm tra điều kiện rút tiền và trả về trạng thái."""
    fee = 1100
    total_deduction = amount + fee
    
    if amount <= 0 or amount % 50000 != 0:
        return "INVALID_AMOUNT"
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
    
    return "OK"

def execute_withdrawal(total_deduction, amount):
    """Trừ tiền từ tài khoản và máy ATM."""
    global atm_vault_balance, user_account_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount

def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư\n2. Nạp tiền\n3. Rút tiền\n4. Kết thúc giao dịch")
        print("=====================================")
        choice = input("Vui lòng chọn giao dịch (1-4): ")
        
        if choice == '1':
            display_balances()
            
        elif choice == '2':
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                if amount <= 0: print("Số tiền không hợp lệ")
                else:
                    if deposit_money(amount):
                        print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
            except ValueError:
                print("Dữ liệu không hợp lệ")
                
        elif choice == '3':
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                status = check_withdrawal_rules(amount)
                
                if status == "INVALID_AMOUNT":
                    if amount <= 0: print("Số tiền không hợp lệ")
                    else: print("Số tiền rút phải là bội số của 50,000")
                elif status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ.")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                else:
                    print("Giao dịch đang xử lý...")
                    print(f"Phí giao dịch: 1,100 VND")
                    execute_withdrawal(amount + 1100, amount)
                    print(f"Bạn đã rút thành công {amount:,} VND.")
                    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")
            except ValueError:
                print("Dữ liệu không hợp lệ")
                
        elif choice == '4':
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()