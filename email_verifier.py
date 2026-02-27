import hashlib
import requests

def verify(email):

    email_hash=hashlib.md5(email.lower().encode()).hexdigest()

    url=f"https://www.gravatar.com/avatar/{email_hash}?d=404"

    r=requests.get(url)

    return r.status_code==200
