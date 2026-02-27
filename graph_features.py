from neo4j import GraphDatabase
import config

driver = GraphDatabase.driver(
    config.NEO4J_URI,
    auth=(config.NEO4J_USER, config.NEO4J_PASSWORD)
)

def extract(username):

    try:

        with driver.session() as session:

            result = session.run("""
            MATCH (u:Username {name:$u})-[:FOUND_ON]->(a)
            RETURN count(a)
            """, u=username)

            record = result.single()

            platform_count = record[0] if record else 0

            result = session.run("""
            MATCH (u:Username {name:$u})-[:HAS_EMAIL]->(e)
            RETURN count(e)
            """, u=username)

            record = result.single()

            email_count = record[0] if record else 0

            return platform_count, email_count

    except:

        return 0, 0
