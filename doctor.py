from person import Person
class Doctor(Person):
    def __init__(self):
      super().__init__()
      self.doctorId = getInt("doctorId:")
      self.specialization = getText("specialization:")
      self.experience = getInt("experience:")

    def showInfo(self):
        super().showInfo(self)
        print("SPECIALIZATION:",self.specialization)
        print("EXPERIENCE:",self.experience)
