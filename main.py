import api_discovery
import crawler
import predictor

import sherlock_scanner

import email_generator
import email_verifier
import email_osint

import graph_db
import graph_features
import hybrid_ml

from concurrent.futures import ThreadPoolExecutor


def scan_user(user, keyword, graph, result_queue):

    profiles = sherlock_scanner.scan(user)

    if profiles:

        platform_count, email_count = graph_features.extract(user)

        confidence = hybrid_ml.predict(
            keyword,
            user,
            True,
            platform_count,
            email_count
        )

        for p in profiles:

            graph.link(
                keyword,
                user,
                p["platform"],
                p["url"],
                "",
                confidence
            )

            result_queue.put({
                "username": user,
                "platform": p["platform"],
                "url": p["url"],
                "confidence": confidence
            })


def run(keyword, result_queue):

    graph = graph_db.Graph()

    discovered = set()

    discovered.update(api_discovery.discover(keyword))
    discovered.update(crawler.crawl(keyword))
    discovered.update(predictor.predict(keyword))

    emails = set()

    for u in discovered:
        emails.update(email_generator.generate(u))

    for email in emails:

        if email_verifier.verify(email):

            discovered.update(
                email_osint.gravatar_lookup(email)
            )

    print("Total usernames:", len(discovered))

    with ThreadPoolExecutor(max_workers=10) as executor:

        for user in discovered:

            executor.submit(
                scan_user,
                user,
                keyword,
                graph,
                result_queue
            )
