import streamlit as st
import pandas as pd
from utility_guard.meter_rules import evaluate_meter_spike, SAMPLE_METER_CASES

st.set_page_config(page_title="Smart Utility & Meter Spike Guard", layout="wide")
st.title("Smart Utility & Meter Spike Guard")
st.write("मीटर रीडिंग, लिमिट उपयोग (`limit_used_pct`), स्पाइक अनुपात (`spike_ratio`) और सुरक्षित सीमा (`Safe Cap`) जाँचें।")

with st.sidebar:
    st.header("मीटर इनपुट")
    monthly_limit = st.number_input("मासिक सीमा (Units / Limit)", min_value=1.0, value=400.0, step=10.0)
    used_units = st.number_input("अब तक इस्तेमाल यूनिट्स", min_value=0.0, value=340.0, step=10.0)
    avg_reading = st.number_input("सामान्य औसत रीडिंग", min_value=0.1, value=15.0, step=1.0)
    latest_reading = st.number_input("नई / ताज़ा रीडिंग", min_value=0.0, value=36.0, step=1.0)

report = evaluate_meter_spike(
    monthly_limit=monthly_limit,
    used_units=used_units,
    avg_reading=avg_reading,
    latest_reading=latest_reading,
    case_name="Live Meter Check",
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Alert Status", report.alert_status)
c2.metric("Limit Used %", f"{report.limit_used_pct}%", f"Remaining: {report.remaining_units}")
c3.metric("Spike Ratio", f"{report.spike_ratio}x", f"Avg: {report.avg_reading}")
c4.metric("Safe Reading Cap", f"{report.safe_reading_cap}")

if report.alert_status == "HIGH_SPIKE":
    st.error(f"**HIGH_SPIKE:** {report.reason}")
elif report.alert_status == "MODERATE_WATCH":
    st.warning(f"**MODERATE_WATCH:** {report.reason}")
else:
    st.success(f"**NORMAL:** {report.reason}")

sample_rows = []
for item in SAMPLE_METER_CASES:
    r = evaluate_meter_spike(
        monthly_limit=item["monthly_limit"],
        used_units=item["used_units"],
        avg_reading=item["avg_reading"],
        latest_reading=item["latest_reading"],
        case_name=item["name"],
    )
    sample_rows.append(r.to_dict())

st.subheader("सैंपल मीटर केसेस")
st.dataframe(pd.DataFrame(sample_rows), use_container_width=True)
