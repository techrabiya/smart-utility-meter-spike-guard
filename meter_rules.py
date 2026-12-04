from dataclasses import dataclass, asdict
from typing import List, Dict, Any
import streamlit as st
import pandas as pd


@dataclass
class MeterGuardReport:
    case_name: str
    monthly_limit: float
    used_units: float
    remaining_units: float
    avg_reading: float
    latest_reading: float
    limit_used_pct: float
    spike_ratio: float
    alert_status: str
    safe_reading_cap: float
    reason: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def evaluate_meter_spike(
    monthly_limit: float,
    used_units: float,
    avg_reading: float,
    latest_reading: float,
    case_name: str = "Meter Reading Check",
    high_spike_ratio: float = 2.0,
    high_limit_pct: float = 80.0,
    watch_spike_ratio: float = 1.5,
    watch_limit_pct: float = 85.0,
    safe_cap_multiplier: float = 1.20,
) -> MeterGuardReport:
    if monthly_limit <= 0:
        raise ValueError("monthly_limit must be greater than 0")
    if avg_reading <= 0:
        raise ValueError("avg_reading must be greater than 0")
    if used_units < 0 or latest_reading < 0:
        raise ValueError("used_units and latest_reading cannot be negative")

    limit_used_pct = round((used_units / monthly_limit) * 100, 2)
    spike_ratio = round(latest_reading / avg_reading, 2)
    remaining_units = round(monthly_limit - used_units, 2)
    safe_reading_cap = round(avg_reading * safe_cap_multiplier, 2)

    if spike_ratio >= high_spike_ratio and limit_used_pct >= high_limit_pct:
        alert_status = "HIGH_SPIKE"
        reason = (
            f"Latest reading ({latest_reading}) is {spike_ratio}x of average ({avg_reading}) "
            f"and {limit_used_pct}% of monthly limit ({monthly_limit}) is already used."
        )
    elif spike_ratio >= watch_spike_ratio or limit_used_pct >= watch_limit_pct:
        alert_status = "MODERATE_WATCH"
        reason = (
            f"Watch condition triggered: spike ratio is {spike_ratio}x "
            f"and monthly limit usage is {limit_used_pct}%."
        )
    else:
        alert_status = "NORMAL"
        reason = (
            f"Meter usage is normal: spike ratio is {spike_ratio}x "
            f"and only {limit_used_pct}% of the monthly limit is used."
        )

    return MeterGuardReport(
        case_name=case_name,
        monthly_limit=round(monthly_limit, 2),
        used_units=round(used_units, 2),
        remaining_units=remaining_units,
        avg_reading=round(avg_reading, 2),
        latest_reading=round(latest_reading, 2),
        limit_used_pct=limit_used_pct,
        spike_ratio=spike_ratio,
        alert_status=alert_status,
        safe_reading_cap=safe_reading_cap,
        reason=reason,
    )


SAMPLE_METER_CASES: List[Dict[str, Any]] = [
    {
        "name": "1. Normal Consumption",
        "monthly_limit": 500,
        "used_units": 180,
        "avg_reading": 18,
        "latest_reading": 20,
    },
    {
        "name": "2. Sudden Spike Near Limit",
        "monthly_limit": 400,
        "used_units": 340,
        "avg_reading": 15,
        "latest_reading": 36,
    },
    {
        "name": "3. Near Monthly Limit",
        "monthly_limit": 300,
        "used_units": 264,
        "avg_reading": 12,
        "latest_reading": 13,
    },
    {
        "name": "4. Moderate Jump Watch",
        "monthly_limit": 500,
        "used_units": 250,
        "avg_reading": 20,
        "latest_reading": 32,
    },
]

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

sample_rows = [
    evaluate_meter_spike(
        monthly_limit=item["monthly_limit"],
        used_units=item["used_units"],
        avg_reading=item["avg_reading"],
        latest_reading=item["latest_reading"],
        case_name=item["name"],
    ).to_dict()
    for item in SAMPLE_METER_CASES
]

st.subheader("सैंपल मीटर केसेस")
st.dataframe(pd.DataFrame(sample_rows), use_container_width=True)
