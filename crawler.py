import requests
from bs4 import BeautifulSoup

def crawl(keyword):

    usernames=set()

    url=f"https://duckduckgo.com/html/?q={keyword}"

    r=requests.get(url)

    soup=BeautifulSoup(r.text,"html.parser")

    for link in soup.find_all("a"):

        href=str(link.get("href"))

        if "github.com/" in href:
            usernames.add(href.split("/")[-1])

        if "reddit.com/user/" in href:
            usernames.add(href.split("/")[-1])

    return list(usernames)
