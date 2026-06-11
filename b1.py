import logging

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


balance = 0


def deposit(amount):
    global balance

    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount} VND."
        )
        raise InvalidAmountError

    balance += amount
    logging.info(
        f"Deposit successful: +{amount} VND. Current Balance: {balance}"
    )


def transfer(phone, amount):
    global balance

    if amount <= 0:
        logging.error(
            f"InvalidAmountError: Attempted to process {amount} VND."
        )
        raise InvalidAmountError

    if amount > balance:
        logging.error(
            f"InsufficientBalanceError: Attempted to transfer "
            f"{amount} VND with balance {balance} VND."
        )
        raise InsufficientBalanceError

    if amount >= 10000000:
        logging.warning(
            f"High value transaction detected: {amount} VND to {phone}"
        )

    balance -= amount

    logging.info(
        f"Transfer successful: -{amount} VND to {phone}. "
        f"Current Balance: {balance}"
    )


while True:
    print("\n===== VÍ MOMO =====")
    print("1. Nạp tiền")
    print("2. Chuyển tiền")
    print("3. Xem log")
    print("4. Xem số dư")
    print("5. Thoát")

    choice = input("Chọn: ")

    if choice == "1":
        try:
            amount = int(input("Nhập số tiền: "))
            deposit(amount)
            print("Nạp tiền thành công!")
            print("Số dư:", format(balance, ","))
        except ValueError:
            print("Vui lòng nhập số.")
        except InvalidAmountError:
            print("Số tiền phải lớn hơn 0.")

    elif choice == "2":
        try:
            phone = input("Nhập SĐT: ")
            amount = int(input("Nhập số tiền: "))

            transfer(phone, amount)

            print("Chuyển tiền thành công!")
            print("Số dư:", format(balance, ","))

        except ValueError:
            print("Vui lòng nhập số.")
        except InvalidAmountError:
            print("Số tiền phải lớn hơn 0.")
        except InsufficientBalanceError:
            print("Số dư không đủ.")

    elif choice == "3":
        try:
            with open("momo_transactions.log", "r") as file:
                logs = file.readlines()
                for log in logs[-5:]:
                    print(log.strip())
        except FileNotFoundError:
            print("Chưa có log.")

    elif choice == "4":
        print("Số dư hiện tại:", format(balance, ","), "VND")

    elif choice == "5":
        logging.info("System shutdown")
        print("Cảm ơn bạn đã sử dụng.")
        break

    else:
        print("Lựa chọn không hợp lệ.")