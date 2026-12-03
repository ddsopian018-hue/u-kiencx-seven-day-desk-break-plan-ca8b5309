"""Seven-Day Desk-Break Plan — one timed desk-break routine per day.

Writes the plan to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

TEXT = "All moves seated unless it says stand; move slowly, never bounce or force a stretch. Mon 9:05, 4 min — Neck: chin tucks x10 (5s each), ear-to-shoulder holds 15s a side, 3 slow shoulder rolls. Sit tall, feet flat, never yank. Tue 10:30, 5 min — Eyes: every 20 min, look 20 feet away for 20s; palm your eyes 30s; blink x20; wrist circles x10 each way. Wed 13:00, 5 min — Posture: shoulder-blade squeeze 5s x8, hands clasped behind, chest opener 20s, stand and reach up 10s. Thu 11:00, 4 min — Back: seated twist 20s a side, knee-to-chest 15s a leg, ankle circles x10, then shoulder rolls back x5. Fri 15:00, 5 min — Breath: in 4s, hold 4s, out 6s x6, drop shoulders on every exhale, unclench your jaw. Sat 10:00, 5 min — Best of: your two favourite moves from Mon-Fri, 2 min each, finish with 60s slow breathing. Sun, 5 min — Walk: 4-min gentle walk, then 60s slow breathing (in 4, out 6). Stop anything that hurts; gentle beats heroic. Repeat weekly, swapping any move you dislike."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
