from hospital import Hospital
import os
import msvcrt
hospital = Hospital()

def menu():
    options = ["Add Doctor", "Add Patient", "Show All Doctors", "Show All Patients",
               "Create Appointments", "Show All Appointments","Exit"]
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
            hospital.showDoctors()
        elif choice == 3:
            hospital.showPatients()
        elif choice == 4:
            hospital.createAppointment()
        elif choice == 5:
            hospital.showAppointments()
        elif choice == 6:
            break
        input("\nDavam etmək üçün Enter basin...")
      except Exception as e:
        print(e)


app()