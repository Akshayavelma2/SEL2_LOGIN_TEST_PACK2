from src.hr_system import calculate_tax


def test_tax_free_salary():
    assert calculate_tax(400000) == 0


def test_taxable_salary():
    assert calculate_tax(600000) == 60000