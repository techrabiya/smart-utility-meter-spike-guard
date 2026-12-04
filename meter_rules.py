from dataclasses import dataclass, asdict
from typing import List, Dict, Any
import json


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


def run_meter_samples(cases: List[Dict[str, Any]], as_json: bool = False) -> List[MeterGuardReport]:
    reports: List[MeterGuardReport] = []

    for idx, item in enumerate(cases, start=1):
        report = evaluate_meter_spike(
            monthly_limit=item["monthly_limit"],
            used_units=item["used_units"],
            avg_reading=item["avg_reading"],
            latest_reading=item["latest_reading"],
            case_name=item.get("name", f"Sample Case {idx}"),
        )
        reports.append(report)

        print(f"=== [{idx}] {report.case_name} ===")
        print(
            f"Limit: {report.monthly_limit} | Used: {report.used_units} "
            f"| Remaining: {report.remaining_units}"
        )
        print(
            f"Avg Reading: {report.avg_reading} | Latest Reading: {report.latest_reading} "
            f"| Safe Cap: {report.safe_reading_cap}"
        )
        print(
            f"limit_used_pct: {report.limit_used_pct}% | spike_ratio: {report.spike_ratio}x "
            f"| alert_status: {report.alert_status}"
        )
        print(f"Reason: {report.reason}")
        print("-" * 65)

    if as_json:
        print(json.dumps([r.to_dict() for r in reports], indent=2, ensure_ascii=False))

    return reports


SAMPLE_METER_CASES: List[Dict[str, Any]] = [
    {
        "name": "1. Normal Consumption (सामान्य खपत)",
        "monthly_limit": 500,
        "used_units": 180,
        "avg_reading": 18,
        "latest_reading": 20,
    },
    {
        "name": "2. Sudden Spike Near Limit (अचानक उछाल)",
        "monthly_limit": 400,
        "used_units": 340,
        "avg_reading": 15,
        "latest_reading": 36,
    },
    {
        "name": "3. Near Monthly Limit (सीमा के करीब खपत)",
        "monthly_limit": 300,
        "used_units": 264,
        "avg_reading": 12,
        "latest_reading": 13,
    },
    {
        "name": "4. Moderate Jump Watch (मध्यम उछाल)",
        "monthly_limit": 500,
        "used_units": 250,
        "avg_reading": 20,
        "latest_reading": 32,
    },
]


if __name__ == "__main__":
    run_meter_samples(SAMPLE_METER_CASES, as_json=False)
