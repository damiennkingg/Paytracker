# PayTrack
A Python web application for estimating gross earnings for employees working variable shifts.

## Problem
Irregular hours and premium rates make weekly earnings difficult to estimate.

## Features
Regular, Sunday and overtime pay; configurable multipliers; weekly, monthly and annual estimates; interactive chart; CSV export; validation and automated tests.

## Run locally
Requires Python 3.10+.
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m streamlit run app.py
```

## Tests
```bash
python -m pytest -q
```

## Method
Each category is hours × rate × multiplier, rounded to cents using Decimal and half-up rounding. Weekly gross is the sum of categories. Annual estimate is weekly gross × 52; monthly estimate is annual / 12.

## Limitations
Gross pay only; no tax, statutory payroll compliance, overlapping premiums, or persistent employee database. Hours must be mutually exclusive. Rates are user-defined. Forecasts assume identical weeks. Use fictional employee data in public demos.

## Next steps
Add daily shift entry, historical reports, and a documented tax estimation module. Add your own screenshot and describe your modifications before publishing.
