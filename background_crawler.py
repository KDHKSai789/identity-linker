import time
import main

KEYWORDS=set()

def add_keyword(k):
    KEYWORDS.add(k)

def run():

    while True:

        for k in KEYWORDS:
            main.run(k)

        time.sleep(1800)
