from utils import *
from datetime import datetime
from patient import Patient
from doctor import Doctor
from appointment import Appointment
class Hospital:
    def __init__(self):
        self.name = getText("HOSPITAL NAME:")
        self.doctors = []
        self.patients = []
        self.appointments = []

    def addDoctor(self):
        self.doctor = Doctor()
        self.doctors.append(self.doctor)
        print("succefly added")
    def addPatient(self):
        self.patient = Patient()
        self.patients.append(self.patient)
        print("succefly added")

    def showDoctors(self):
        if not self.doctors:
            print("Hələ həkim yoxdur.")
        for d in self.doctors:
            d.showInfo()
            print("-" * 25)

    def showPatients(self):
        if not self.patients:
            print("Hələ xəstə yoxdur.")
        for p in self.patients:
            p.showInfo()
            print("-" * 25)

    def createAppointment(self):
        self.doctorId = getInt("DOCTORid:")
        self.patientId = getInt("PATIENTid:")
        
        patientFound = False
        doctorFound = False

        for i in self.patients:
            if i.patientId == self.patientId:
                patientFound = True

        for i in self.doctors:
            if i.doctorId == self.doctorId:
                doctorFound = True
                
        if patientFound and doctorFound:
         self.date = datetime.now()
         self.appointments.append([self.doctorId,self.patientId,self.date])
         print("succefly added")
    def showAppointments(self):
        print(self.appointments)