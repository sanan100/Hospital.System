from datetime import datetime
from utils import *
class Appointment():
    def __init__(self):
        self.appointmentId = getint("APPOINTMENTid:")
        self.patient = getText("PATIENT:")
        self.doctor = getText("DOCTOR:")
        self.date = datetime.now()

    
    def showInfo(self):
        print("DOCTOR:",self.doctor)
        print("PATIENT:",self.patient)
        print("APPOINTMENT DATE:",self.date)