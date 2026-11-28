from pathlib import Path
from io import BytesIO
from urllib.request import urlopen
from zipfile import ZipFile

import pandas as pd

url = "https://archive.ics.uci.edu/static/public/320/student+performance.zip"
with urlopen(url) as response:
    archive = ZipFile(BytesIO(response.read()))

with archive.open("student.zip") as nested_archive:
    student_archive = ZipFile(BytesIO(nested_archive.read()))

with student_archive.open("student-mat.csv") as source:
    df = pd.read_csv(source, sep=";")
print("ORIGINAL DATASET")
print(df.head())
print("\nDATASET INFORMATION")
df.info()
print("\nMISSING VALUES")
print(df.isnull().sum())
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna(df[col].mode()[0])
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())
df["Total_Marks"] = df["G1"] + df["G2"] + df["G3"]
df["Average_Marks"] = df["Total_Marks"] / 3
df["Result"] = df["G3"].apply(
    lambda x: "Pass" if x >= 10 else "Fail"
)
print("\nDATASET WITH NEW COLUMNS")
print(df[["G1", "G2", "G3", "Total_Marks",
          "Average_Marks", "Result"]].head())
print("\n1. AVERAGE MARKS PER SCHOOL")
print(df.groupby("school")["Average_Marks"].mean())
print("\n2. AVERAGE MARKS PER GENDER")
print(df.groupby("sex")["Average_Marks"].mean())
print("\n3. PASS AND FAIL COUNT")
print(df["Result"].value_counts())
print("\n4. STUDENTS WITH AVERAGE MARKS >= 15")
print(df[df["Average_Marks"] >= 15][
    ["school", "sex", "G1", "G2", "G3", "Average_Marks"]
])
print("\n5. AVERAGE MARKS PER STUDY TIME")
print(df.groupby("studytime")["Average_Marks"].mean())
output_path = Path(__file__).resolve().parent / "clean.csv"
df.to_csv(output_path, index=False)
print("\nCleaned dataset saved successfully as clean.csv")