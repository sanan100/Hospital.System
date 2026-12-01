from utils import *
from datetime import datetime
from patient import Patient
from doctor import Doctor
class Hospital:
    def __init__(self):
        self.name = getText("HOSPITAL NAME:")
        self.doctors = []
        self.patients = []
        self.appointments = []

    def addDoctor(self):
        self.doctor = Doctor()
        self.doctors.append(self.doctor)

    def addPatient(self):
        self.patient = Patient()
        self.patients.append(self.patient)

    def shoWDoctors(self):
        print(self.doctors)

    def showPatients(self):
        print(self.patients)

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

    def showAppointments(self):
        print(self.appointmets)