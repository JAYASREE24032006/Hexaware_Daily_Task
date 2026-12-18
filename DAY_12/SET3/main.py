from abc import ABC, abstractmethod
from enum import Enum


class VisitType(Enum):
    OUTPATIENT = "Outpatient"
    INPATIENT = "Inpatient"
    EMERGENCY = "Emergency"


class Patient:
    def __init__(self, patient_id, name):
        if not patient_id.strip():
            raise ValueError("Patient ID cannot be empty.")
        self.patient_id = patient_id.strip()
        self.name = name


class Doctor:
    def __init__(self, doctor_id, name, department):
        self.doctor_id = doctor_id
        self.name = name
        self.department = department


class Visit(ABC):
    visit_type: VisitType

    def __init__(self, patient, doctor, visit_id):
        self.patient: Patient = patient
        self.doctor: Doctor = doctor
        self.visit_id = visit_id

    @property
    def patient_identifier(self):
        return self.patient.patient_id

    @abstractmethod
    def calculate_bill(self):
        pass


class OutPatientVisit(Visit):
    visit_type = VisitType.OUTPATIENT

    def __init__(self, patient, doctor, visit_id, consultation, lab=0):
        super().__init__(patient, doctor, visit_id)
        self.consultation = consultation
        self.lab = lab

    def calculate_bill(self):
        return self.consultation + self.lab


class InPatientVisit(Visit):
    visit_type = VisitType.INPATIENT

    def __init__(self, patient, doctor, visit_id, days, rate, treatment):
        super().__init__(patient, doctor, visit_id)
        self.days = days
        self.rate = rate
        self.treatment = treatment

    def calculate_bill(self):
        return self.days * self.rate + self.treatment


class EmergencyVisit(Visit):
    visit_type = VisitType.EMERGENCY

    def __init__(self, patient, doctor, visit_id, fee, surcharge):
        super().__init__(patient, doctor, visit_id)
        self.fee = fee
        self.surcharge = surcharge

    def calculate_bill(self):
        return self.fee + self.surcharge


def monthly_report():
    data = [
        [12000, 15000, 13500],
        [18000, 17500, 19000],
        [9000, 11000, 10500]
    ]
    departments = ["Cardiology", "Orthopaedics", "Emergency"]
    print("\nDEPARTMENT MONTHLY TOTALS (INR)")
    for name, row in zip(departments, data):
        print(f"{name:<14} row total: {sum(row):,.2f}")
    for month, column in zip(["Jan", "Feb", "Mar"], zip(*data)):
        print(f"{month:<14} column total: {sum(column):,.2f}")


def main():
    patients = [
        Patient("P001", "Asha"), Patient("P002", "Bala"),
        Patient("P003", "Charan"), Patient("P004", "Divya")
    ]
    doctors = [
        Doctor("D01", "Dr. Kumar", "Cardiology"),
        Doctor("D02", "Dr. Meena", "Orthopaedics"),
        Doctor("D03", "Dr. Ravi", "Emergency"),
        Doctor("D04", "Dr. Nila", "Cardiology")
    ]
    visits: list[Visit] = [
        OutPatientVisit(patients[0], doctors[0], "V001", 700, 300),
        InPatientVisit(patients[1], doctors[1], "V002", 3, 2500, 6000),
        EmergencyVisit(patients[2], doctors[2], "V003", 1500, 2000),
        OutPatientVisit(patients[3], doctors[3], "V004", 800)
    ]
    print("SET 3 - HOSPITAL BILL SUMMARY (INR)")
    print("VISIT PATIENT ID    TYPE        DEPARTMENT          BILL")
    totals: dict[str, float] = {}
    for v in visits:
        amount = v.calculate_bill()
        dept = v.doctor.department
        totals[dept] = totals.get(dept, 0) + amount
        print(f"{v.visit_id:<5} {v.patient.name:<7} "
              f"{v.patient_identifier:<5} {v.visit_type.value:<11} "
              f"{dept:<14} {amount:>10,.2f}")
    print(f"Grand total: {sum(totals.values()):,.2f}")
    print("\nDEPARTMENT BILL TOTALS")
    for name, amount in totals.items():
        print(f"{name}: {amount:,.2f}")

    monthly_report()
    try:
        visits[0].patient_identifier = "P999"
    except AttributeError:
        print("\nRead-only patient identifier validation: PASS")


if __name__ == "__main__":
    main()
