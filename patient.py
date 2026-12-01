from person import Person
from utils import *
class Patient(Person):
    def __init__(self):
        super().__init__()
        self.patientId = getInt("patientId:")
        self.bloodGroup = getBloodGroup("BloodGroup:")
        self.__medicalHistory = []
    def showInfo(self):
        super().showInfo()
        print("PATIENTid:",self.patientId)
        print("BLOOD GROUP:",self.bloodGroup)
        history = ", ".join(self.__medicalHistory) if self.__medicalHistory else "-"
        print("MEDICAL HISTORY:", history)

    def getMedicalHistory(self):
        return list(self.__medicalHistory)

    def updateMedicalHistory(self):
        note = getText("newMedicalHistory: ")
        self.__medicalHistory.append(note)
        print("succefly updated")
