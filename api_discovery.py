import requests

HEADERS = {"User-Agent": "IL"}

def github(keyword):

    try:
        r = requests.get(
            f"https://api.github.com/search/users?q={keyword}",
            headers=HEADERS
        )

        data = r.json()

        if "items" in data:
            return [u["login"] for u in data["items"]]

    except:
        pass

    return []


def gitlab(keyword):

    try:
        r = requests.get(
            f"https://gitlab.com/api/v4/users?search={keyword}",
            headers=HEADERS
        )

        data = r.json()

        if isinstance(data, list):
            return [u["username"] for u in data if "username" in u]

    except:
        pass

    return []


def reddit(keyword):

    try:
        r = requests.get(
            f"https://www.reddit.com/search.json?q={keyword}&type=user",
            headers=HEADERS
        )

        data = r.json()

        return list(set(
            post["data"]["author"]
            for post in data["data"]["children"]
        ))

    except:
        pass

    return []


def discover(keyword):

    users = set()

    users.update(github(keyword))
    users.update(gitlab(keyword))
    users.update(reddit(keyword))

    return list(users)
