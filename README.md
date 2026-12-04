Smart Utility & Meter Spike Guard ⚡📊

A clean, rule-first Python logic tool built to track household utility usage, spot sudden meter or bill spikes early, monitor monthly limit usage, and calculate a clear Safe Reading Cap for the next cycle. 🚀🧠

What Is This Project & What Does It Mean? 📖

💡 Simple Meaning: It is a rule-based utility guard that checks a new meter reading or usage entry against your monthly cap and normal average before a sudden spike catches you off guard.

🔍 In Plain Words: Given a monthly limit, total units used so far, usual average reading, and the latest reading, it computes limit_used_pct and spike_ratio and returns a clear status (HIGH_SPIKE, MODERATE_WATCH, or NORMAL) along with a Safe Reading Cap.

How Can This Help You? 🤝

💡 Spot Sudden Spikes Early: Helps catch an unusual jump in usage right away instead of waiting until the full bill arrives.

🛡️ Set a Safe Next Reading: Provides a clear safe_reading_cap (round(avg_reading * 1.20, 2)) to keep upcoming usage controlled.

🧠 Clear, Explainable Logic: Every verdict comes from transparent rules and clean arithmetic so anyone can verify how the result was reached.

Core Idea 💡

Turning everyday utility and meter numbers into transparent, rule-based checks so sudden jumps or tight monthly limits are caught early instead of being hidden inside opaque logic. 📐🔍

Real-Life Use Cases 🏠

1. ⚡ Monthly Electricity Units: Spot a sharp jump in usage mid-month before the bill gets heavy.
2. 💧 Water & Utility Limits: Keep track of how much of a monthly allowance has already been used.
3. 🛡️ Next-Reading Planning: Use safe_reading_cap as a practical guide for upcoming usage.

Key Points 🔑

1. 📊 Monthly Usage Meter (limit_used_pct): Tells you what percentage of your monthly allowance is already gone.
2. 📈 Spike Ratio Check (spike_ratio): Compares the latest reading against your normal average to catch sharp jumps right away.
3. 🚨 Clear Status Tiers: Separates cases into HIGH_SPIKE, MODERATE_WATCH, and NORMAL using straightforward rules.
4. 🛡️ Safe Reading Cap: Computes round(avg_reading * 1.20, 2) so you have a practical ceiling for the next reading.
5. 🛑 Zero-Division & Edge Protection: Handles tricky boundary numbers cleanly without breaking or returning messy outputs.
6. 🧩 Clean Rule Module: Keeps all decision rules organized inside utility_guard/meter_rules.py for quick testing and updates.
7. 🌱 Easy to Expand: Ready to connect with CSV/Excel imports, monthly comparisons, or interactive Streamlit screens.

Links 🔗

🌐 Live App:https://smart-utility-meter-spike-guard-amgo59qrunbzyhlujubp3b.streamlit.app/

💻 Code (GitHub):https://github.com/techrabiya/smart-utility-meter-spike-guard

Creator 👩‍💻
  Rabiya Razzaq Khan (TechRabiya) — Building practical, explainable Python tools one project at a time. 🚀✨

Built with clarity and consistency—open to feedback, ideas, and improvements! 🌟
