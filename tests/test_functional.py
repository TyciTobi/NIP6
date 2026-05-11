import pytest

from src.manager import Manager
from src.models import Parameters


def test_sum_of_tenants_equals_apartment_costs():
    parameters = Parameters()
    manager = Manager(parameters)

    combos = set((bill.apartment, bill.settlement_year, bill.settlement_month) for bill in manager.bills)
    assert combos, "No bills in test data"

    for apartment, year, month in combos:
        apt_settlement = manager.get_settlement(apartment, year, month)
        assert apt_settlement is not None

        tenant_settlements = manager.create_tenants_settlements(apt_settlement)
        if not tenant_settlements:
            continue

        total_from_tenants = sum(ts.total_due_pln for ts in tenant_settlements)

        assert total_from_tenants == pytest.approx(apt_settlement.total_due_pln, rel=1e-9, abs=1e-6)


def test_get_debtors_returns_none_when_all_paid():
    parameters = Parameters()
    manager = Manager(parameters)

    debtors = manager.get_debtors('apart-polanka', 2025, 1)
    assert isinstance(debtors, list)
    assert debtors == []


def test_get_tax_calculation():
    parameters = Parameters()
    manager = Manager(parameters)

    tax = manager.get_tax(2025, 1, 0.085)
    assert isinstance(tax, int)
    assert tax == 638
