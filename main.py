import os
line = "Sorry I'm late: I locked myself out in my socks holding a banana, and the locksmith had questions."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(line + "\n")
