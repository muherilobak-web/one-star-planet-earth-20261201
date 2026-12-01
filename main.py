# One-star review of Planet Earth, framed as a review of a bad app.
# Why this lands: everyone has lived the exact annoyances it lists — a
# trial expiring without notice, money gone with no refund, a program you
# cannot remove. Those three beats are mundane app frustrations, so the
# reader recognises the defect from their own phone before they notice
# the joke is about a planet. The punchline waits until the last clause
# because "customer service ignored me for decades" only bites once the
# review frame is fully believed; putting it first would give the gag away.

ENTRY = "One star: the free trial of childhood ended with no warning, no refund, and no uninstall button — customer service has ignored me for decades."

if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
