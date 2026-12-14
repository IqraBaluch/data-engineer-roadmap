class BankAccount:
    """Represent a bank account with its own balance."""

    def __init__(self,balance):
        """store starting blanace for account!"""
        self.balance = balance
      

    def deposit(self,deposit):
        # self.deposit = self.balance + deposit
        self.balance = self.balance + deposit
    def withdraw(self, withdraw):
        if withdraw <= self.balance:
            self.balance = self.balance - withdraw
        else:
            print("Insufficoient balance! ")

amina = BankAccount(50)
noor = BankAccount(0)
amina.deposit(20)
amina.deposit(10)
amina.withdraw(50)
print(amina.balance)
noor.deposit(10)
noor.withdraw(20)
print(noor.balance)
