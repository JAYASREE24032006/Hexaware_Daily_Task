from dataclasses import dataclass

@dataclass
class Applicant:
    name: str
    age: int
    monthly_income: float
    emi: float
    credit_score: int
    employment_type: str
    existing_loans: int

def check_age(age):
    if type(age) is not int:
        raise ValueError("Age must be an integer.")
    if age < 0:
        raise ValueError("Age cannot be negative.")
    return 21 <= age <= 60

def check_income(monthly_income, emi):
    if monthly_income <= 0:
        raise ValueError("Monthly income must be positive.")
    if emi <= 0:
        raise ValueError("EMI must be positive.")
    return monthly_income >= 3 * emi

def get_credit_score_band(credit_score):
    if type(credit_score) is not int:
        raise ValueError("Credit score must be an integer.")
    if not 300 <= credit_score <= 900:
        raise ValueError("Credit score must be between 300 and 900.")
    bands = [
        (750, "Excellent", 8.5),
        (700, "Good", 9.5),
        (650, "Average", 11.0),
        (300, "Low", 0.0)
    ]
    for minimum, category, rate in bands:
        if credit_score >= minimum:
            return {"category": category, "interest_rate": rate}

def check_employment(employment_type, monthly_income):
    employment_type = employment_type.lower()
    if employment_type == "salaried":
        return True
    if employment_type == "self-employed":
        return monthly_income >= 30000
    raise ValueError("Invalid employment type.")

def check_existing_loans(existing_loans):
    if type(existing_loans) is not int:
        raise ValueError("Existing loan count must be an integer.")
    if existing_loans < 0:
        raise ValueError("Existing loan count cannot be negative.")
    return existing_loans <= 2

def validate_applicant(applicant):
    if not isinstance(applicant, Applicant):
        raise ValueError("Invalid applicant object.")
    if not applicant.name.strip():
        raise ValueError("Applicant name cannot be empty.")
    return (
        check_age(applicant.age)
        and check_income(applicant.monthly_income, applicant.emi)
        and get_credit_score_band(
            applicant.credit_score
        )["category"] != "Low"
        and check_employment(
            applicant.employment_type, applicant.monthly_income
        )
        and check_existing_loans(applicant.existing_loans)
    )

def is_loan_eligible(applicant):
    return validate_applicant(applicant)
