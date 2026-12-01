from utils import *
class Person:
    def __init__(self,name,surname,age,phone):
        self.name = getText("Name:")
        self.surname = getText("Surname:")
        self.age = getAge("Age:")
        self.phone = getText("Phone")

    def showInfo(self):
        print(f"NAME: {self.name}\nSURNAME: {self.surname}\nAGE: {self.age}\nPHONE: {self.phone}")