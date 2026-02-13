'''Task: Votes Analysis
Identify the restaurants with the highest and
lowest number of votes.
Analyze if there is a correlation between the
number of votes and the rating of a
restaurant'''
import pandas as pd
import matplotlib.pyplot as plt

# ===== Step 1: Load Dataset =====
df = pd.read_csv("restaurants.csv")

# ===== Step 2: Restaurant with Highest Votes =====
max_votes_row = df.loc[df['Votes'].idxmax()]
print("===== Restaurant with Highest Votes =====")
print("Name:", max_votes_row['Restaurant Name'])
print("Votes:", max_votes_row['Votes'])
print("Rating:", max_votes_row['Aggregate rating'])

# ===== Step 3: Restaurant with Lowest Votes =====
min_votes_row = df.loc[df['Votes'].idxmin()]
print("\n===== Restaurant with Lowest Votes =====")
print("Name:", min_votes_row['Restaurant Name'])
print("Votes:", min_votes_row['Votes'])
print("Rating:", min_votes_row['Aggregate rating'])

# ===== Step 4: Correlation Between Votes and Rating =====
correlation = df['Votes'].corr(df['Aggregate rating'])
print("\n===== Correlation Between Votes and Rating =====")
print(round(correlation, 3))

# ===== Step 5: Scatter Plot =====
plt.figure()
plt.scatter(df['Votes'], df['Aggregate rating'], s=5)
plt.xlabel("Number of Votes")
plt.ylabel("Aggregate Rating")
plt.title("Votes vs Aggregate Rating")
plt.show()

# ===== Step 6: Save Results =====
summary = pd.DataFrame({"Highest Voted"})