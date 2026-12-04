"""Demo data seeding for the analytics dashboard."""
from src.database.db import DatabaseManager


def seed_baseline_analytics(db: DatabaseManager) -> None:
    """Pre-populates sample historical analytics to demonstrate KPI dashboards."""
    try:
        kpis = db.get_analytics_kpis()
        if kpis["totalSessions"] == 0:
            print("[Init] Seeding baseline clinical trial session records...")
            # Seed 12 sample sessions
            sample_errors = [
                ["BP_NO_SLOUCH"],
                ["BP_UNCROSSED_LEGS"],
                ["BP_ARM_HEART_LEVEL"],
                ["BP_NO_SLOUCH", "BP_ARM_HEART_LEVEL"],
                [],
                [],
                ["WT_STANDING_UPRIGHT"],
                ["ECG_ARMS_RESTING"],
            ]
            for i, errs in enumerate(sample_errors):
                meas = "BP" if i < 6 else ("Weight" if i < 9 else "ECG")
                s_id = db.create_session(meas)
                dur = 12000 + (i * 1500)
                success = len(errs) <= 2
                db.complete_session(s_id, success=success)
                db.log_analytics_summary(s_id, meas, dur, errs, triggered=success)
                for e in errs:
                    db.log_posture_event(s_id, e)
    except Exception as e:
        print(f"[Init] Warning during database seeding: {e}")
