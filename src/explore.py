import pandas as pd
import os
import networkx as nx
from collections import Counter

# -------- LOAD JSONL --------
def load_jsonl(folder_path):
    all_data = []
    for file in os.listdir(folder_path):
        if file.endswith(".jsonl"):
            try:
                df = pd.read_json(f"{folder_path}/{file}", lines=True)
                all_data.append(df)
            except:
                print(f"Skipping {file}")
    return pd.concat(all_data, ignore_index=True)

# Load data
orders = load_jsonl("data/sales_order_headers")
items = load_jsonl("data/sales_order_items")

# -------- BUILD GRAPH --------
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

print("Graph created!")
print("Nodes:", len(G.nodes))
print("Edges:", len(G.edges))

# -------- TOP PRODUCT --------
product_count = Counter()

for node in G.nodes:
    if node.startswith("Product_"):
        neighbors = list(G.neighbors(node))
        order_count = sum(1 for n in neighbors if n.startswith("Order_"))
        product_count[node] = order_count

top_product = product_count.most_common(1)

# -------- TOP CUSTOMER (FIXED 🔥) --------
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

print("Top Product:", top_product)
print("Top Customer:", top_customer)