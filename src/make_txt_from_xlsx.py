# Libraries
import pandas as pd

# Load the Excel file
df = pd.read_excel("./data/jokes.xlsx", engine="openpyxl")

# Extract jokes from the first column (adjust if needed)
jokes = df.iloc[:, 0].dropna().astype(str).tolist()

# Save to a text file
with open("./data/jokes.txt", "w", encoding="utf-8") as f:
    for joke in jokes:
        f.write(joke.strip() + "\n")