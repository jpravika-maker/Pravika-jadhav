# ==========================================================
# SMART SHOPPING RECOMMENDATION SYSTEM
# USING APRIORI ALGORITHM
# ==========================================================


import pandas as pd

from mlxtend.preprocessing import TransactionEncoder

from mlxtend.frequent_patterns import apriori

from mlxtend.frequent_patterns import association_rules

import networkx as nx

import matplotlib.pyplot as plt



# ==========================================================
# BLOCK 1: LOAD DATASET
#
# Concept:
# Reads supermarket transaction data from CSV file
# ==========================================================


data = pd.read_csv("dataset.csv")


print("\nDataset:")
print(data)



# ==========================================================
# BLOCK 2: CREATE TRANSACTION LIST
#
# Concept:
# Convert CSV data into shopping baskets
#
# Example:
# Transaction 1:
# Milk, Bread, Butter
#
# ==========================================================


transactions = []


for transaction in data['Transaction'].unique():

    items = data[data['Transaction'] == transaction]['Item'].tolist()

    transactions.append(items)



print("\nTransactions:")

print(transactions)




# ==========================================================
# BLOCK 3: ONE HOT ENCODING
#
# Concept:
# Converts text data into True/False format
#
# Apriori works only on boolean data
#
# ==========================================================


encoder = TransactionEncoder()


encoded_data = encoder.fit(transactions).transform(transactions)


dataset = pd.DataFrame(

    encoded_data,

    columns=encoder.columns_

)



print("\nApriori Input Data:")

print(dataset)




# ==========================================================
# BLOCK 4: APPLY APRIORI ALGORITHM
#
# Concept:
# Finds frequently purchased item combinations
#
# min_support=0.3 means:
# item should appear in 30% transactions
#
# ==========================================================


frequent_items = apriori(

    dataset,

    min_support=0.3,

    use_colnames=True

)



print("\nFrequent Items:")

print(frequent_items)




# ==========================================================
# BLOCK 5: CREATE ASSOCIATION RULES
#
# Concept:
# Creates relationship between products
#
# Example:
#
# Milk ---> Bread
#
# ==========================================================


rules = association_rules(

    frequent_items,

    metric="confidence",

    min_threshold=0.5

)



print("\nAssociation Rules:")


print(

rules[

[
'antecedents',

'consequents',

'support',

'confidence',

'lift'

]

]

)




# ==========================================================
# BLOCK 6: PRODUCT RECOMMENDATION SYSTEM
#
# Concept:
# User enters product name
# System suggests related products
#
# ==========================================================


# ==========================================================
# PRODUCT RECOMMENDATION SYSTEM
#
# Concept:
# Removes duplicate recommendations
# ==========================================================


product = input("\nEnter product name: ")

product = product.strip().title()


print("\nRecommended Products:")


recommendations = set()


for index, row in rules.iterrows():

    if product in row['antecedents']:

        for item in row['consequents']:

            recommendations.add(item)



if len(recommendations) > 0:

    for item in recommendations:

        print(item)

else:

    print("No recommendation found")



# ==========================================================
# BLOCK 7: GRAPH VISUALIZATION
#
# Concept:
# Shows product relationship network
#
# Example:
#
# Milk ------ Bread
#
# ==========================================================


G = nx.Graph()



for index,row in rules.iterrows():


    first = list(row['antecedents'])[0]


    second = list(row['consequents'])[0]


    G.add_edge(first,second)




plt.figure(figsize=(8,6))


nx.draw(

    G,

    with_labels=True,

    node_size=2000

)



plt.title(

"Product Relationship Graph"

)


plt.show()