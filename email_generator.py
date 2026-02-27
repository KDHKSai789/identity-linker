def generate(username):

    domains=[
        "gmail.com",
        "protonmail.com",
        "outlook.com",
        "yahoo.com"
    ]

    emails=[]

    for d in domains:
        emails.append(f"{username}@{d}")

    return emails
