from datetime import datetime
from utils import *
class Appointment():
    def __init__(self):
        self.appointmentId = getInt("APPOINTMENTid:")
        self.patient = getText("PATIENT:")
        self.doctor = getText("DOCTOR:")
        self.date = datetime.now()
        print("succefly added")
    
    def showInfo(self):
        print("APPOINTMENT ID:", self.appointmentId)
        print("DOCTOR:",self.doctor)
        print("PATIENT:",self.patient)
        print("APPOINTMENT DATE:",self.date)