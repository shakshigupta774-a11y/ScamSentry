
import pandas as pd

# Load the SMS Spam Collection dataset
data = pd.read_csv(
    "data/SMSSpamCollection.txt",
    sep="\t",
    header=None,
    names=["label", "message"],
    encoding="latin-1"
)

# Convert labels into numerical values
data["label"] = data["label"].map({
    "ham": 0,
    "spam": 1
})

# Remove missing and duplicate records
data = data.dropna()
data = data.drop_duplicates()

# Display dataset information
print("Dataset loaded successfully!")
print("\nDataset shape:", data.shape)

print("\nLabel distribution:")
print(data["label"].value_counts())

print("\nSample messages:")
print(data.head())

# Save cleaned dataset
data.to_csv("data/messages.csv", index=False)

print("\nCleaned dataset saved to data/messages.csv")
