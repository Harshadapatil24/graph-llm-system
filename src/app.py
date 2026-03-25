import streamlit as st
import pandas as pd
import os
import networkx as nx
from collections import Counter

st.title("📊 Graph-Based Data Assistant")

# ---------------- Load Data ----------------
def load_jsonl(folder_path):
    all_data = []
    for file in os.listdir(folder_path):
        if file.endswith(".jsonl"):
            try:
                df = pd.read_json(f"{folder_path}/{file}", lines=True)
                all_data.append(df)
            except:
                pass
    return pd.concat(all_data, ignore_index=True)

orders = load_jsonl("data/sales_order_headers")
items = load_jsonl("data/sales_order_items")

# ---------------- Build Graph ----------------
G = nx.Graph()

# Customer → Order
for _, row in orders.iterrows():
    customer = f"Customer_{row['soldToParty']}"
    order = f"Order_{row['salesOrder']}"
    G.add_edge(customer, order)

# Order → Product
for _, row in items.iterrows():
    order = f"Order_{row['salesOrder']}"
    product = f"Product_{row['material']}"
    G.add_edge(order, product)

# ---------------- Top Product ----------------
product_count = Counter()

for node in G.nodes:
    if node.startswith("Product_"):
        neighbors = list(G.neighbors(node))
        order_count = sum(1 for n in neighbors if n.startswith("Order_"))
        product_count[node] = order_count

top_product = product_count.most_common(1)

# ---------------- Top Customer (FIXED 🔥) ----------------
customer_count = Counter()

for node in G.nodes:
    if node.startswith("Customer_"):
        orders = list(G.neighbors(node))

        total_products = 0

        for order in orders:
            if order.startswith("Order_"):
                products = list(G.neighbors(order))
                total_products += sum(1 for p in products if p.startswith("Product_"))

        customer_count[node] = total_products

top_customer = customer_count.most_common(1)

# ---------------- QUERY FUNCTION (NO LLM ❌) ----------------
def answer_query(query):
    q = query.lower().strip()

    # PRODUCT
    if "product" in q or "item" in q:
        return f"Top product is {top_product}"

    # CUSTOMER
    if (
        "customer" in q
        or "buyer" in q
        or "buy" in q
        or "buys" in q
        or "bought" in q
        or "purchase" in q
    ):
        return f"Top customer is {top_customer}"

    # DEFAULT
    return "This system answers only dataset-related queries."

# ---------------- UI ----------------
query = st.text_input("Ask your question:")

if query:
    st.write("### Answer:")
    st.write(answer_query(query))