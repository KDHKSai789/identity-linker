import subprocess
import json
import os
import tempfile
import config


def scan(username):

    profiles = []

    temp_dir = tempfile.mkdtemp()

    cmd = [
        config.MAIGRET_PATH,
        username,
        "--json", "simple",
        "--folderoutput", temp_dir,
        "--no-progressbar"
    ]

    try:

        subprocess.run(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        # correct filename for your Maigret version
        report_file = os.path.join(
            temp_dir,
            f"report_{username}_simple.json"
        )

        if os.path.exists(report_file):

            with open(report_file, "r", encoding="utf-8") as f:

                data = json.load(f)

                # correct structure for simple JSON
                if isinstance(data, list):

                    for site in data:

                        if site.get("status") == "Claimed":

                            profiles.append({
                                "platform": site.get("site_name"),
                                "url": site.get("url_user")
                            })

    except Exception as e:

        print("Maigret error:", e)

    return profiles
