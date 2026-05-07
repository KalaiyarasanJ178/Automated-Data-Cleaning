import pandas as pd
import matplotlib.pyplot as plt
import os 
os.makedirs("report", exist_ok=True)
# Load dataset
print("Loading dataset...")
df = pd.read_csv("dataset.csv")

print("Original Dataset:")
print(df)

print("\nOriginal Shape:", df.shape)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing numerical values
for col in df.select_dtypes(include='number').columns:
    df[col] = df[col].fillna(df[col].mean())

# Fill missing categorical values
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].fillna("Unknown")

# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

print("\nCleaned Dataset:")
print(df)

print("\nCleaned Shape:", df.shape)

# Save cleaned dataset
output_path = "report/cleaned_dataset.csv"
df.to_csv(output_path, index=False)

# Generate summary statistics
summary = df.describe(include='all')

# Save report
with open("report/report.txt", "w") as f:
    f.write("DATA CLEANING REPORT\n")
    f.write("=====================\n\n")
    f.write(f"Final Shape: {df.shape}\n\n")
    f.write(str(summary))

# Generate chart
numeric_cols = df.select_dtypes(include='number').columns

if len(numeric_cols) > 0:
    df[numeric_cols[0]].hist()
    plt.title(f"{numeric_cols[0]} Distribution")
    plt.xlabel(numeric_cols[0])
    plt.ylabel("Frequency")
    plt.savefig("report/chart.png")

print("\nAutomation Completed Successfully!")