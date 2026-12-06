from decimal import Decimal
import pytest
from payroll import calculate_pay

def test_standard_week():
    assert calculate_pay(15, 40, 0, 0)['Weekly gross'] == 600

def test_premiums():
    assert calculate_pay(14.21, 20, 5, 0)['Weekly gross'] == Decimal('390.78')

def test_overtime():
    assert calculate_pay(20, 10, 0, 2, 1.5, 2)['Weekly gross'] == 280

def test_zero():
    assert calculate_pay(15, 0, 0, 0)['Annual estimate'] == 0

@pytest.mark.parametrize('args', [(-1,20,0,0),(15,169,0,0),(15,20,0,0,0.5,1.5)])
def test_invalid(args):
    with pytest.raises(ValueError):
        calculate_pay(*args)
