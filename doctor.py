from person import Person
from utils import *
class Doctor(Person):
    def __init__(self):
      super().__init__()
      self.doctorId = getInt("doctorId:")
      self.specialization = getText("specialization:")
      self.experience = getInt("experience:")
    def showInfo(self):
        super().showInfo()
        print("DOCTOR ID:", self.doctorId)
        print("SPECIALIZATION:",self.specialization)
        print("EXPERIENCE:",self.experience)
