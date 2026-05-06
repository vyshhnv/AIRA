import time
from db import get_all_leads, mark_followup_sent
from followup import send_email, generate_message


CHECK_INTERVAL = 3600  # 1 hour


def should_send_followup(lead):
    """
    Decide whether to send follow-up
    """

    # Only new leads
    if lead.get("status") != "new":
        return False

    # Must have email
    if not lead.get("email"):
        return False

    # Avoid duplicate emails
    if lead.get("followup_sent") == 1:
        return False

    return True


def run_scheduler():
    print("🚀 Follow-up scheduler started...")

    while True:
        try:
            leads = get_all_leads()

            for lead in leads:
                if should_send_followup(lead):

                    print(f"📩 Sending email to {lead.get('email')}")

                    msg = generate_message(lead)
                    send_email(lead["email"], msg)

                    # mark as sent
                    mark_followup_sent(lead["phone"])

            print("⏳ Waiting for next cycle...\n")
            time.sleep(CHECK_INTERVAL)

        except Exception as e:
            print("❌ Scheduler error:", e)
            time.sleep(60)


if __name__ == "__main__":
    run_scheduler()