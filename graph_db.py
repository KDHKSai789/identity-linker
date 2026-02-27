from neo4j import GraphDatabase
import config

class Graph:

    def __init__(self):

        self.driver=GraphDatabase.driver(
            config.NEO4J_URI,
            auth=(config.NEO4J_USER,config.NEO4J_PASSWORD)
        )

    def link(self,person,username,platform,url,email,confidence):

        with self.driver.session() as session:

            session.run("""
            MERGE (p:Person{name:$person})
            MERGE (u:Username{name:$username})
            MERGE (a:Account{url:$url})
            MERGE (e:Email{address:$email})

            MERGE (p)-[:HAS_USERNAME]->(u)
            MERGE (u)-[:FOUND_ON]->(a)
            MERGE (u)-[:HAS_EMAIL]->(e)

            SET u.confidence=$confidence
            """,
            person=person,
            username=username,
            url=url,
            email=email,
            confidence=confidence)
