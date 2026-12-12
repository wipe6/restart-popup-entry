line = 'Restart required to update. Nothing is wrong; we just need you to close the 47 tabs you were definitely going to read.'
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as out:
    out.write(line + "\n")
print(line)
