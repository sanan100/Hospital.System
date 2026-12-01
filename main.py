from hospital import Hospital
import os
import msvcrt
hospital = Hospital("BAKU HOSPITAL")

def menu():
    options = ["Add Doctor", "Add Patient", "Show All Doctors", "Show All Patients",
               "Create Appointmets", "Show All Appointmets","Exit"]
    selected = 0
    while True:
        os.system("cls")
        print("====== MENU ======\n")
        for i, option in enumerate(options):
            print(">" if i == selected else " ", i + 1, option)

        key = msvcrt.getch()
        if key in (b'\xe0', b'\x00'):
            key = msvcrt.getch()
            if key == b'H':
                selected = (selected - 1) % len(options)
            elif key == b'P':
                selected = (selected + 1) % len(options)
        elif key == b'\r':
            return selected

def app():
    while True:
      try:
        choice = menu()
        os.system("cls")
        if choice == 0:
            hospital.addDoctor()
        elif choice == 1:
            hospital.addPatient()
        elif choice == 2:
            hospital.shoWDoctors
        elif choice == 3:
            hospital.showPatients()
        elif choice == 4:
            hospital.createAppointment()
        elif choice == 5:
            hospital.showAppointments
        elif choice == 8:
            break
        input("\nDavam etmək üçün Enter basin...")
      except:
        print("please enter correct data")


app()