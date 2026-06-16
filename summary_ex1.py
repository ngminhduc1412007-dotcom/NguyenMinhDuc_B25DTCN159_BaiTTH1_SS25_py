import re

class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000
    
    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.account_name = account_name
        self.__balance = 0
        
    @property
    def balance(self):
        return self.__balance
    
    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name.strip():
            print("Ten tai khoan khong duoc de trong!")
            return
        self.__account_name = new_name.strip().upper()
    
    @staticmethod
    def validate_account_number(account_number):
        return bool(re.fullmatch(r'^\d{10}$', account_number))
        
    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee >= 0:
            cls.transaction_fee = new_fee
            return True
        else:
            print("Phi giao dich khong duoc am!")
            return False
    
    def deposit(self, amount):
        if amount <= 0:
            print("So tien giao dich phai lon hon 0!")
            return False
        else:
            self.__balance += amount
            return True
        
    def withdraw(self, amount):
        if amount <= 0:
            print("So tien giao dich phai lon hon 0!")
            return False
        
        total = amount + BankAccount.transaction_fee
        if self.__balance < total:
            print("So du khong du!")
            return False
        else:
            self.__balance -= total
            return True
        
    def display_info(self):
        print("--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")

def create_acc():
    print("----- TAO TK MOI -----")
    while True:
        account_number = input("Nhap stk 10 chu so: ")
        if BankAccount.validate_account_number(account_number):
            break
        print("STK khong hop le!")
        
    while True:
        account_name = input("Nhap ten chu TK: ")
        if account_name.strip():
            break
        print("Ten tai khoan khong duoc de trong!")
        
    account = BankAccount(account_number, account_name)
    print(f"Mo TK thanh cong STK: {account.account_number} - Ten chu TK: {account.account_name}")
    return account

def view_acc(account):
    if account is None:
        print("He thong chua co TK!")
        return
    account.display_info()
    
def banking_trans(account):
    if account is None:
        print("He thong chua co TK!")
        return
    while True:
        print('''
----- GD NAP TIEN / RUT TIEN -----
1. Nap tien
2. Rut tien
0. Thoat          
            ''')
        choice = input("Nhap lua chon cua ban: ")
        if not choice.isdigit():
                print("Lua chon chua hop le!")
                continue
        choice = int(choice)
        match choice:
            case 1:
                try:
                    amount = int(input("Nhap so tien nap: "))
                    if account.deposit(amount):
                        print(f"Nap tien thanh cong! | GD: +{amount} | SD: {account.balance} VND")
                except ValueError:
                    print("So tien khong hop le!")
                                        
            case 2:
                try:
                    amount = int(input("Nhap so tien can rut: "))
                    if account.withdraw(amount):
                        print(f"Rut tien thanh cong! | GD: -{amount} VND | SD: {account.balance} VND")
                except ValueError:
                    print("So tien khong hop le!")
                                    
            case 0:
                print("Quay lai menu chinh ...")  
                break
            
            case _:
                print("Lua chon chua hop le!")
       
def update_account_name(account):
    if account is None:
        print("He thong chua co TK!")
        return
    new_name = input("Nhap ten moi: ")
    old_name = account.account_name
    account.account_name = new_name
    if old_name != account.account_name:
        print(f"Cap nhat thanh cong! Ten moi: {account.account_name}")  
        
def update_fee():
    print(f"Phi giao dich hien tai: {BankAccount.transaction_fee} VND")
    try:
        new_fee = int(input("Nhap phi giao dich moi: "))
        if BankAccount.update_transaction_fee(new_fee):
            print(f"Da cap nhat phi giao dich thanh {BankAccount.transaction_fee} VND")
    except ValueError:
        print("Phi giao dich khong hop le!")
    
def main():
    current_account = None
    while True:
        choice = input('''
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): ''')
        
        if not choice.isdigit():
            print("Lua chon chua hop le!")
            continue
        choice = int(choice)
        match choice:
            case 1:
                current_account  = create_acc()
                
            case 2:
                view_acc(current_account )
                
            case 3:
                banking_trans(current_account )
                
            case 4:
                update_account_name(current_account )

            case 5:
                update_fee()    
                
            case 6:
                print("Thoat chuong trinh ... !")
                break
            
            case _:
                print("Lua chon chua hop le!")
                
if __name__ == "__main__":
    main()