import pandas as pd
import matplotlib.pyplot as plt
df= pd.read_csv('netflix_titles.csv')

#I couldn't reach the Titanic Dataset, So I used Netflix Titles instead
#This data contains missing values and formatting issues and duplicates
df=df.drop(columns=["description" , "listed_in" , "cast", "date_added"])
df=df.dropna(subset=["country"])
df=df.fillna({"director": "Not Listed"})
df=df.drop_duplicates()
print(df.head().to_string())
plt.hist(df["release_year"])
plt.figure(figsize=(8,5))
plt.hist(df["release_year"], bins=20)
plt.title("Distribution of Netflix Titles by Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Titles")
plt.tight_layout()
plt.savefig("histogram.png", dpi=300)
plt.show()


