import hashlib
import requests

def gravatar_lookup(email):

    usernames=[]

    email_hash=hashlib.md5(email.lower().encode()).hexdigest()

    url=f"https://www.gravatar.com/{email_hash}.json"

    try:
        r=requests.get(url)
        if r.status_code==200:
            data=r.json()
            entry=data["entry"][0]
            if "preferredUsername" in entry:
                usernames.append(entry["preferredUsername"])
    except:
        pass

    return usernames
