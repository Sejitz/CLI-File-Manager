
import subprocess
import sys
import time
from pathlib import Path

target = Path(sys.argv[1])

last_change = 0

print(f"Watching: {target}")

while True:
    try:
        current = target.stat().st_mtime

        if current != last_change:
            last_change = current

            subprocess.run("clear", shell=True)
            subprocess.run(["python", str(target)])

        time.sleep(0.5)

    except KeyboardInterrupt:
        print("Watcher stopped.")
        break
