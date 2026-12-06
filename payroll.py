from decimal import Decimal, ROUND_HALF_UP

def calculate_pay(rate, regular, sunday, overtime, sunday_multiplier=1.5, overtime_multiplier=1.5):
    values = [Decimal(str(x)) for x in (rate, regular, sunday, overtime, sunday_multiplier, overtime_multiplier)]
    if any(not x.is_finite() or x < 0 for x in values):
        raise ValueError('Inputs must be finite and non-negative.')
    r, h, s, o, sm, om = values
    if sm < 1 or om < 1:
        raise ValueError('Premium multipliers must be at least 1.')
    if h+s+o > 168:
        raise ValueError('Weekly hours cannot exceed 168.')
    def money(x): return x.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
    result = {'Regular pay': money(r*h), 'Sunday pay': money(r*s*sm), 'Overtime pay': money(r*o*om)}
    total = sum(result.values())
    return {**result, 'Weekly gross': total, 'Monthly estimate': money(total*52/12), 'Annual estimate': money(total*52)}
