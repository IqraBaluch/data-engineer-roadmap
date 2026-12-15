class ParkingSystem:

    def __init__(self,big,medium, small):

        self.big = big 
        self.medium = medium 
        self.small = small


    def addCar(self,CarType):
        if CarType == 1:
            if self.big >= 1:
                self.big = self.big - 1
                return True
            else:
                return False
        elif CarType == 2:
            if self.medium >= 1:
                self.medium = self.medium - 1
                return True
            else:
                return False
        elif CarType == 3:
            if self.small >= 1:
                self.small = self.small - 1
                return True
            else:
                return False
        
parkingobject = ParkingSystem(0,0,1)
print(parkingobject.addCar(2))
p = ParkingSystem(1, 1, 0)
assert p.addCar(1) == True
assert p.addCar(2) == True
assert p.addCar(3) == False
assert p.addCar(1) == False