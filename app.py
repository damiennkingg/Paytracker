import streamlit as st
import pandas as pd
import plotly.express as px
from payroll import calculate_pay

st.set_page_config(page_title='PayTrack', page_icon='💶', layout='wide')
st.title('PayTrack | Employee Payroll Calculator')
st.caption('Estimate gross earnings from variable weekly shifts.')
name = st.text_input('Employee name (optional)')
a,b = st.columns(2)
with a:
    rate = st.number_input('Hourly rate (€)', min_value=0.0, value=14.21, step=0.01)
    regular = st.number_input('Regular hours', min_value=0.0, value=20.0)
    sunday = st.number_input('Sunday hours', min_value=0.0, value=5.0)
with b:
    overtime = st.number_input('Overtime hours', min_value=0.0, value=0.0)
    sm = st.number_input('Sunday multiplier', min_value=1.0, value=1.5)
    om = st.number_input('Overtime multiplier', min_value=1.0, value=1.5)
st.info('Enter each hour only once. Premium rates are configurable, not statutory defaults.')
try:
    result = calculate_pay(rate, regular, sunday, overtime, sm, om)
except ValueError as exc:
    st.error(str(exc))
    st.stop()
cols = st.columns(3)
for col, key in zip(cols, ['Weekly gross','Monthly estimate','Annual estimate']):
    col.metric(key, f'€{result[key]:,.2f}')
chart = pd.DataFrame({'Category': list(result)[:3], 'EUR': [float(v) for v in list(result.values())[:3]]})
st.plotly_chart(px.bar(chart, x='Category', y='EUR', color='Category', title='Weekly earnings breakdown'), use_container_width=True)
# Neutralise spreadsheet formula prefixes in user-provided text.
safe_name = "'" + name if name.lstrip().startswith(('=', '+', '-', '@')) else name
report = pd.DataFrame([{'Employee': safe_name, 'Hourly rate': rate, 'Regular hours': regular, 'Sunday hours': sunday, 'Overtime hours': overtime, 'Sunday multiplier': sm, 'Overtime multiplier': om, **result}])
st.download_button('Download payroll CSV', report.to_csv(index=False), 'payroll_summary.csv', 'text/csv')
st.caption('Gross estimates only. No PAYE, USC, PRSI or other deductions. Monthly and annual estimates assume 52 identical weeks.')
