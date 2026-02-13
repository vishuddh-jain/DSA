'''
class BankAccount:
    def __init__(self, account_holder, current_balance = 0):
        self.account_holder = account_holder
        self.current_balance = current_balance
        
    def deposit(self, amount):
        self.current_balance += amount
        print(f"current balance after depositing {amount} is {self.current_balance}")
        
    def withdraw(self, amount):
        if amount > self.current_balance:
            print("The bank balance is insufficient")
        else:
            self.current_balance -= amount
            print(f"current balance after withdrawing {amount} is {self.current_balance}")
        
    def transfer_fund(self, other, amount):
        if amount > self.current_balance or amount > other.current_balance:
            print("insufficient fund in your bank account")
        else:
            self.current_balance -= amount
            other.current_balance += amount
            print(f"The amount :{amount} is transferred from {self.account_holder} to {other.account_holder}") 


    
acc1 = BankAccount('vishuddh', 1000)
acc2 = BankAccount("Devansh", 3000)
print(acc1.current_balance)
print(acc2.current_balance)


acc2.transfer_fund(acc1, 500)
print(acc1.current_balance)
print(acc2.current_balance)

acc1.transfer_fund(acc2, 5000)
print(acc1.current_balance)
print(acc2.current_balance)
'''

