import pandas as pd
import random
import secrets
import os

MEMBERS_FILE = "data/members.xlsx"
OUTPUT_FILE = "data/assignments.xlsx"

df = pd.read_excel(MEMBERS_FILE)

names = df["Name"].tolist()
emails = df["Email"].tolist()

assigned = names.copy()

valid = False

while not valid:

    random.shuffle(assigned)

    valid = True

    for a, b in zip(names, assigned):

        if a == b:
            valid = False
            break


tokens = []

for _ in range(len(names)):
    tokens.append(
        secrets.token_urlsafe(16)
    )

result = pd.DataFrame({
    "Name": names,
    "Email": emails,
    "AssignedPerson": assigned,
    "Token": tokens,
    "Viewed": "No"
})

result.to_excel(
    OUTPUT_FILE,
    index=False
)

print("Assignments Generated")
print()

for _, row in result.iterrows():

    print(
        f"{row['Name']} : "
        f"{row['Token']}"
    )