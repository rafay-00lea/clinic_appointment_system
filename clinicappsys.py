# doctor.py (MUhammad Abbas 'dev' 14853)
class Doctor:
    def _init_(self, doctor_id, name, specialization, available_days):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.available_days = available_days

class DoctorManager:
    def _init_(self):
        self.doctors = {}

    def add_doctor(self, doctor_id, name, specialization, available_days):
        if doctor_id in self.doctors:
            print("❌ Doctor ID already exists.")
            return
        self.doctors[doctor_id] = Doctor(doctor_id, name, specialization, available_days)
        print("✅ Doctor added successfully.")

    def view_doctors(self):
        if not self.doctors:
            print("No doctors found.")
            return
        print("\n--- Doctor List ---")
        for d in self.doctors.values():
            print(f"ID: {d.doctor_id}, Name: {d.name}, Specialty: {d.specialization}, Available: {d.available_days}")

    def get_doctor(self, doctor_id):
        return self.doctors.get(doctor_id)