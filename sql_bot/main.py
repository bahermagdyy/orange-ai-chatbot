import sqlite3

def connect():
    return sqlite3.connect("inventory.db")

def classify(user_input):
    greetings = ["hi", "hello", "hey"]
    for g in greetings:
        if g in user_input.lower():
            return "greeting"
    return "query"

def execute_sql(query):
    try:
        conn = connect()
        cursor = conn.cursor()
        cursor.execute(query)
        result = cursor.fetchall()
        conn.close()
        return result
    except Exception as e:
        return f"ERROR: {e}"

print("=== Inventory SQL Chatbot ===")
print("Try: how many assets | list assets | hi")
print("type exit to quit\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    intent = classify(user_input)

    if intent == "greeting":
        print("Bot: Hello! How can I help you with inventory?")
        continue

    if "how many" in user_input.lower():
        query = "SELECT COUNT(*) FROM Assets WHERE status='Active';"
    elif "list" in user_input.lower():
        query = "SELECT name FROM Assets WHERE status='Active';"
    else:
        query = "SELECT * FROM Assets WHERE status='Active';"

    result = execute_sql(query)

    if "ERROR" in str(result):
        print("Bot: There was an SQL error.")
    else:
        print("Bot:", result)
