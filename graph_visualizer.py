from neo4j import GraphDatabase
import config
from pyvis.network import Network

driver = GraphDatabase.driver(
    config.NEO4J_URI,
    auth=(config.NEO4J_USER, config.NEO4J_PASSWORD)
)

def generate_graph():

    net = Network(height="600px", width="100%")

    with driver.session() as session:

        result = session.run("""
        MATCH (p:Person)-[:HAS_USERNAME]->(u)-[:FOUND_ON]->(a)
        RETURN p.name, u.name, a.url
        """)

        for record in result:

            person = record[0]
            username = record[1]
            account = record[2]

            net.add_node(person, person, color="red")
            net.add_node(username, username, color="blue")
            net.add_node(account, account, color="green")

            net.add_edge(person, username)
            net.add_edge(username, account)

    net.save_graph("graph.html")
