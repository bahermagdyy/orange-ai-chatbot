from neo4j import GraphDatabase

uri = "bolt://localhost:7687"
username = "neo4j"
password = "neo4j"

driver = GraphDatabase.driver(uri, auth=(username, password))

def run_query(query):
    with driver.session() as session:
        result = session.run(query)
        return [record.data() for record in result]

def classify(user_input):
    user_input = user_input.lower()
    if user_input.startswith("add"):
        return "add"
    elif user_input.startswith("delete"):
        return "delete"
    elif user_input.startswith("edit"):
        return "edit"
    else:
        return "inquire"

print("=== Neo4j Knowledge Graph Chatbot ===")
print("Commands:")
print("add NAME")
print("delete NAME")
print("edit OLDNAME NEWNAME")
print("inquire")
print("type exit to quit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    intent = classify(user_input)

    if intent == "add":
        name = user_input.replace("add ", "")
        query = f"CREATE (p:Person {{name:'{name}'}})"
        run_query(query)
        print(f"Bot: Person '{name}' added successfully.")

    elif intent == "delete":
        name = user_input.replace("delete ", "")
        query = f"MATCH (p:Person {{name:'{name}'}}) DELETE p"
        run_query(query)
        print(f"Bot: Person '{name}' deleted successfully.")

    elif intent == "edit":
        parts = user_input.split()
        if len(parts) == 3:
            old = parts[1]
            new = parts[2]
            query = f"MATCH (p:Person {{name:'{old}'}}) SET p.name='{new}'"
            run_query(query)
            print(f"Bot: Updated '{old}' to '{new}'.")
        else:
            print("Bot: Usage → edit OLDNAME NEWNAME")

    else:
        query = "MATCH (p:Person) RETURN p.name AS name"
        result = run_query(query)
        print("Bot: Current People in Graph:")
        print(result)

driver.close()
