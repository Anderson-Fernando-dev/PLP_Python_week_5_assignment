# Assignment 1: Design Your Own Class!
class banco:
    balance = 0
   
    def __init__(self,person,cash):
        self.perfil =person
        self.createAccount(person,cash)
        pass

    def Deposite(self, cash):
        self.balance = self.balance + cash

    def getBalance(self):
        return f"Balance account: {self.balance}"

    def createAccount(self,person,cash):
        self.balance= self.balance + cash
        return f"Created account success\n Name: {self.perfil.name}\n Corrent cash: {self.balance}"

    def detalhs(self):
        return f"Created account success\n Name: {self.perfil.name}\n Corrent cash: {self.balance}"
        

    
    

class people:
    def __init__(self,name):
        self.name= name


p1= people("Anderson")
x = banco(p1,100)
print(x.detalhs())

#Activity 2
class Vehicle:
   
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        print("Driving")

class Plane(Vehicle):
    def move(self):
        print("Flying")

car = Car()

plane = Plane()

car.move()

plane.move()