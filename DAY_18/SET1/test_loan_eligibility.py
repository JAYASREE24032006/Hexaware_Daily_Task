import os
from dataclasses import replace
import pytest
from loan_eligibility import (
    Applicant, check_age, check_income, get_credit_score_band,
    check_employment, check_existing_loans, is_loan_eligible
)

@pytest.fixture(scope="module")
def module_applicant():
    return Applicant("Jaya", 26, 72000, 20000,
                     785, "salaried", 1)

@pytest.fixture
def applicant(module_applicant):
    return replace(module_applicant)

@pytest.mark.smoke
@pytest.mark.regression
@pytest.mark.parametrize("age", [25, 21, 60])
def test_valid_age(age):
    assert check_age(age) is True

@pytest.mark.regression
@pytest.mark.parametrize("age", [18, 20, 61])
def test_ineligible_age(age):
    assert check_age(age) is False

@pytest.mark.parametrize("age", [-1, 25.5, True, "25"])
def test_invalid_age(age):
    with pytest.raises(ValueError):
        check_age(age)

@pytest.mark.smoke
@pytest.mark.parametrize("income, emi", [(72000, 20000),
                                        (60000, 20000)])
def test_valid_income(income, emi):
    assert check_income(income, emi) is True

@pytest.mark.regression
def test_insufficient_income():
    assert check_income(50000, 20000) is False

@pytest.mark.parametrize("income, emi", [(0, 20000),
                                        (60000, 0)])
def test_invalid_income(income, emi):
    with pytest.raises(ValueError):
        check_income(income, emi)

@pytest.mark.regression
@pytest.mark.parametrize("score, category, rate", [
    (750, "Excellent", 8.5), (780, "Excellent", 8.5),
    (900, "Excellent", 8.5), (700, "Good", 9.5),
    (720, "Good", 9.5), (749, "Good", 9.5),
    (650, "Average", 11.0), (680, "Average", 11.0),
    (699, "Average", 11.0), (300, "Low", 0.0),
    (649, "Low", 0.0)
])
def test_credit_score_bands(score, category, rate):
    assert get_credit_score_band(score) == {
        "category": category, "interest_rate": rate
    }

@pytest.mark.parametrize("score", [299, 901, 700.5, True])
def test_invalid_credit_score(score):
    with pytest.raises(ValueError):
        get_credit_score_band(score)

@pytest.mark.smoke
@pytest.mark.parametrize("kind, income, expected", [
    ("Salaried", 25000, True),
    ("self-employed", 40000, True),
    ("self-employed", 30000, True),
    ("self-employed", 29999, False)
])
def test_employment(kind, income, expected):
    assert check_employment(kind, income) is expected

def test_invalid_employment_type():
    with pytest.raises(ValueError):
        check_employment("unemployed", 40000)

@pytest.mark.parametrize("count, expected", [
    (0, True), (1, True), (2, True), (3, False)
])
def test_existing_loans(count, expected):
    assert check_existing_loans(count) is expected

@pytest.mark.parametrize("count", [-1, 1.5, False])
def test_invalid_existing_loans(count):
    with pytest.raises(ValueError):
        check_existing_loans(count)

@pytest.mark.smoke
@pytest.mark.regression
def test_loan_approval(applicant):
    assert is_loan_eligible(applicant) is True

@pytest.mark.regression
@pytest.mark.parametrize("updates", [
    {"age": 18}, {"credit_score": 649},
    {"existing_loans": 3}, {"monthly_income": 50000},
    {"employment_type": "self-employed",
     "monthly_income": 29999, "emi": 5000}
])
def test_loan_rejection(applicant, updates):
    assert is_loan_eligible(replace(applicant, **updates)) is False

@pytest.mark.parametrize("name", ["", "  "])
def test_empty_applicant_name(applicant, name):
    with pytest.raises(ValueError):
        is_loan_eligible(replace(applicant, name=name))

def test_invalid_applicant_object():
    with pytest.raises(ValueError):
        is_loan_eligible(None)

@pytest.mark.skipif(
    os.getenv("RUN_SLOW_TESTS") != "1",
    reason="Set RUN_SLOW_TESTS=1 to enable."
)
def test_extended_loan_validation(applicant):
    boundary = replace(applicant, age=60, credit_score=650,
                       monthly_income=30000, emi=10000,
                       employment_type="self-employed",
                       existing_loans=2)
    assert is_loan_eligible(boundary) is True
