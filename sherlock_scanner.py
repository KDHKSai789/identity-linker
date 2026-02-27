import subprocess
import config


def scan(username):

    profiles = []

    cmd = [
        config.SHERLOCK_PATH,
        username,
        "--print-found",
        "--no-color"
    ]

    process = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1
    )

    # read output live
    for line in process.stdout:

        if "http" in line:

            try:

                parts = line.strip().split(":")

                platform = parts[0].strip()
                url = parts[-1].strip()

                profiles.append({
                    "platform": platform,
                    "url": url
                })

            except:
                pass

    process.wait()

    print("Sherlock found:", len(profiles))

    return profiles
