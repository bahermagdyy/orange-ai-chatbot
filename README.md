# Orange AI Chatbot Project

## Overview
This project contains two terminal-based AI chatbots:

1. Inventory Chatbot (SQLite)
2. Knowledge Graph Chatbot (Neo4j)

Both applications run entirely in the terminal.

---

## 1️⃣ SQL Inventory Chatbot

Features:
- Intent Classification (Greeting / Query)
- Active records filtering
- Inventory queries
- SQLite backend

Run:

cd sql_bot
python3 main.py

---

## 2️⃣ Neo4j Knowledge Graph Chatbot

Features:
- CRUD operations (Add / Delete / Edit / Inquire)
- Real-time graph database interaction
- CLI based interaction

Run:

cd neo4j_bot
python3 main.py

---

## Requirements

pip install neo4j

Java 17+
Neo4j Community 5+

---

## Architecture

User → Intent Classifier → Query Generator → Database → Response Generator
