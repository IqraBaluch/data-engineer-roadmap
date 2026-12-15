# there are 2 types of classes
# 1. built in classes list/dict/str/tuple/
# 2. user defined classes: that we cretae

class Atm:

    # cunstrocture
    # variables in class are always create inside cunstructore 
    def __init__(self):
        #two varibales
         # atm pin
        # atm balance
        
        self.pin  = " "
        self.balance = 0 
        print("executed without being called bcs im custroctor!")
        self.menu()

        #functionalities of ATM machine
        # pin set
        # add money
    def menu(self):
        user_input = input("""
    Hi how can I help you?
    1. Press 1 to create pin
    2. Press 2 to change pin
    3. Press 3 to check balance
    4. Press 4 to withdraw
    5. Anything else to exit
    """)

        if user_input == '1':
            # create pin
            self.creat_pin()
        elif user_input == '2':
            self.change_pin()
            # chnage pw
        elif user_input == '3':
            self.check_balance()
        #     #check baalnce
        elif user_input == '4':

            self.withdraw_balance()
            #withdraw
        # else:
        #     #quit

    def creat_pin(self):
        user_pin = input("Enter your pin: ")
        self.pin = user_pin

        user_balance = int(input("Enter your balance! "))
        self.balance = user_balance

        print("Pin created successfullyy")
        self.menu()

    def change_pin(self):
        old_pin = input("Enter old pin")
        if old_pin == self.pin:
            new_pin = input("Enter a new pin ")
            self.pin = new_pin
            print("Pin created successfullyy")
            self.menu()
        else:
            print("Wrong ping, Unable to change pin")
            self.menu()
    def check_balance(self):
        user_pin = input("Enter your pin: ")
        if user_pin == self.pin:
            print("Your balance is: ",self.balance )
        else:
            print("Wrong pin")
    def withdraw_balance(self):
        user_pin = input("Enter yoru pin: ")
        if user_pin == self.pin:
            withdrae_amount = int(input("Enter amount to with draw "))
            if withdrae_amount <= self.balance:
                self.balance = self.balance - withdrae_amount
                print("Withdrawl successful")
                print("current balance is: ", self.balance)
                self.menu() 
            
            else:
                print("Insufficeint Balance")
        self.menu()          

        
   # class can have thousands of lines of code and would still not show an output if 
   #object of the class is not created

obj = Atm()
print(type(obj))

