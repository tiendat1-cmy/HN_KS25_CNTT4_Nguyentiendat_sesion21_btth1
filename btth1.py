import logging

from test_btth1 import (
    Wallet,
    InvalidAmountError,
    InsufficientBalanceError,
    TransactionLogger
)
logging.basicConfig(
    filename="momo_transactions.log ",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)
wallet = Wallet()
def format_curency(amount):
    return f"{amount:,}"
def deposit_money(wallet):
    print("\n --- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount = int(input("Nhập số tiền cần nạp: "))
            wallet.deposit(amount)

            print(f"\nNạp tiền thành công: {format_curency(amount)} VNĐ")
            print(f"Số dư hiện tại:{format_curency(amount)} VNĐ")
            break
        except ValueError:
            logging.error("Invalid numeric input for deposit")
            print("Lỗi: Vui lòng nhập số tiền hợp lệ ")
        except InvalidAmountError as error:
            logging.error(" InvalidAmountError: :%s",error)
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0")
def transfer_money(wallet):
    print("\n --- CHUYỂN TIỀN ---")
    try:
        phone = input("Nhập số điện thoại người nhận: ").strip()
        amount = int(input("Nhập số tiền cần chuyển khoản: "))
        wallet.transfer(phone,amount)
        print(f"\nChuyển tiền thành công tới số điện thoại {phone}")
        print(f"Số tiền đã chuyển: {amount} VNĐ")
        print(f"Số dư còn lại: {format_curency(wallet.balance)} VNĐ")
    except ValueError as error:
        logging.error(" InvalidAmountError: :%s",error)
        if "Phone number" in str(error):
            print("Lỗi số điện thoại phải gồm 10 chữ số")
        else :
            logging.error("ValueError: Invalid numeric input for transfer." )
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

    except InvalidAmountError as error:
        logging.error("InvalidAmountError: %s",error)
        print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
    except InsufficientBalanceError as error:
        logging.error(
            "InsufficientBalanceError: %s",
            error
        )

        print("\nGiao dịch thất bại:Số dư của bạn không đủ.")
        print(f"Số dư hiện tại: {format_curency(wallet.balance)} VND")
def show_log():
    log = (TransactionLogger.read_last_five_events())
    if not log:
        print("\n Chưa có giao dịch nào trong hệ thống !")
        return
    print("5 sự kiện gần nhất !")
    for inxdex,logs in enumerate(log,start=1):
        print(f"{inxdex} . {logs.strip()}")
def show_balance(wallet):
    balance = wallet.get_balance()
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {balance}")
    logging.info(f"Balance checked. Current Balance: {balance}")

def main():
    while True:
        choice = input("""========== VÍ MOMO GIẢ LẬP ==========
1. Nạp tiền vào ví
2. Chuyển tiền
3. Xem lịch sử hệ thống
4. Xem số dư tài khoản                       
5. Thoát chương trình 
===============================================
Chọn chức năng (1-5):""")
        match choice:
            case "1":
                deposit_money(wallet)
            case "2":
                transfer_money(wallet)
            case "3":
                show_log()
            case "4" :
                show_balance(wallet)
            case "5":
                print("Cảm ơn bạn đã sử dụng dịch vụ và dừng chương trình.")
                logging.info("System shutdown và kết thúc.")
                break
            case _ :
                print("Vui lòng nhập đúng định dạng !")
                continue

if __name__ == "__main__":
    main()