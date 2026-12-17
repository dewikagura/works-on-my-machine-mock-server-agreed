import os  # writes the one-line excuse to /output/entry.txt

ENTRY = "'Works on my machine' because my machine is the mock server I wrote myself — every test agreed with me, production was the first colleague to say no, and the README stops where the agreement did."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
