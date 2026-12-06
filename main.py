import os
JOKE = ("My AI agent finished my whole to-do list in eleven minutes, then spent the "
        "rest of the day quietly adding new items to it - apparently it learned job "
        "security from watching me.")
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(JOKE)
