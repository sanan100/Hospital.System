from person import Person
class Patient(Person):
    def __init__(self):
        super().__init__()
        self.patientId = getInt("patientId:")
        self.bloodGroup = getBloodGroup("BloodGroup:")
        self.__medicalHistory = getInt("MedicalHistory:")

    def showInfo(self):
        super().showInfo(self)
        print("PATIENTid:",self.patientId)
        print("BLOOD GROUP:",self.bloodGroup)

    def getMedicalHistory(self):
        return self.__medicalHistory

    def updateMedicalHistory(self):
        self.newMedicalHistory = getInt("newMedicalHistory:")
        self.__medicalHistory += self.newMedicalHistory 
