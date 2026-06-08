import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==============================
# LOAD DATASET
# ==============================

df = pd.read_csv("dataset.csv")

print("Original Dataset Shape:", df.shape)

# ==============================
# DATA CLEANING
# ==============================

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing numerical values with mean
numeric_cols = df.select_dtypes(include=np.number).columns

for col in numeric_cols:
    df[col].fillna(df[col].mean(), inplace=True)

# Fill missing categorical values with mode
categorical_cols = df.select_dtypes(include='object').columns

for col in categorical_cols:
    df[col].fillna(df[col].mode()[0], inplace=True)

# Remove Duplicates
duplicates = df.duplicated().sum()
df.drop_duplicates(inplace=True)

print("\nDuplicates Removed:", duplicates)

# Remove Outliers using IQR
for col in numeric_cols:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    df = df[(df[col] >= lower) & (df[col] <= upper)]

print("Dataset Shape After Cleaning:", df.shape)

# Save cleaned data
df.to_csv("cleaned_dataset.csv", index=False)

# ==============================
# EXPLORATORY DATA ANALYSIS
# ==============================

print("\nSummary Statistics:")
print(df.describe())

print("\nCorrelation Matrix:")
print(df.corr(numeric_only=True))

# ==============================
# CREATE FOLDER FOR GRAPHS
# ==============================

if not os.path.exists("graphs"):
    os.makedirs("graphs")

sns.set_style("whitegrid")

# ==============================
# GRAPH 1 - Employee Count by Department
# ==============================

plt.figure(figsize=(8,5))
sns.countplot(data=df, x='Department')
plt.title("Employee Count by Department")
plt.tight_layout()
plt.savefig("graphs/department_count.png")
plt.show()

# ==============================
# GRAPH 2 - Salary Distribution
# ==============================

plt.figure(figsize=(8,5))
sns.histplot(df['Salary'], kde=True)
plt.title("Salary Distribution")
plt.tight_layout()
plt.savefig("graphs/salary_distribution.png")
plt.show()

# ==============================
# GRAPH 3 - Age vs Salary
# ==============================

plt.figure(figsize=(8,5))
sns.scatterplot(
    data=df,
    x='Age',
    y='Salary',
    hue='Department'
)

plt.title("Age vs Salary")
plt.tight_layout()
plt.savefig("graphs/age_vs_salary.png")
plt.show()

# ==============================
# GRAPH 4 - Experience vs Salary
# ==============================

plt.figure(figsize=(8,5))
sns.regplot(
    data=df,
    x='Experience',
    y='Salary'
)

plt.title("Experience vs Salary")
plt.tight_layout()
plt.savefig("graphs/experience_vs_salary.png")
plt.show()

# ==============================
# GRAPH 5 - Salary by Department
# ==============================

plt.figure(figsize=(10,5))
sns.boxplot(
    data=df,
    x='Department',
    y='Salary'
)

plt.title("Salary by Department")
plt.tight_layout()
plt.savefig("graphs/salary_boxplot.png")
plt.show()

# ==============================
# GRAPH 6 - Performance Score
# ==============================

plt.figure(figsize=(8,5))
sns.histplot(
    df['PerformanceScore'],
    bins=10,
    kde=True
)

plt.title("Performance Score Distribution")
plt.tight_layout()
plt.savefig("graphs/performance_distribution.png")
plt.show()

# ==============================
# GRAPH 7 - Average Salary by Department
# ==============================

avg_salary = df.groupby('Department')['Salary'].mean()

plt.figure(figsize=(8,5))
avg_salary.sort_values().plot(kind='bar')

plt.title("Average Salary by Department")
plt.ylabel("Salary")
plt.tight_layout()
plt.savefig("graphs/avg_salary_department.png")
plt.show()

# ==============================
# GRAPH 8 - Correlation Heatmap
# ==============================

plt.figure(figsize=(8,6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("graphs/correlation_heatmap.png")
plt.show()

# ==============================
# GRAPH 9 - Pair Plot
# ==============================

sns.pairplot(
    df[
        ['Age',
         'Experience',
         'Salary',
         'PerformanceScore']
    ]
)

plt.savefig("graphs/pairplot.png")
plt.show()

# ==============================
# REPORT
# ==============================

with open("analysis_report.txt", "w") as f:

    f.write("DATA CLEANING & VISUALIZATION REPORT\n")
    f.write("="*50 + "\n\n")

    f.write(f"Records After Cleaning: {len(df)}\n")
    f.write(f"Duplicates Removed: {duplicates}\n\n")

    f.write("Summary Statistics:\n")
    f.write(str(df.describe()))

print("\nProject Completed Successfully!")
print("Generated Files:")
print("1. cleaned_dataset.csv")
print("2. analysis_report.txt")
print("3. graphs folder containing all visualizations")