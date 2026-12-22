pip install pandas

import pandas as pd

data= pd.read_csv("C:/Users/manoj/OneDrive/Desktop/Project-DA/DataCoSupplyChainDataset.csv",encoding_errors='ignore')

#Standardaized
data.columns = (
    data.columns
      .str.strip()
      .str.lower()
      .str.replace(' ', '_')
      .str.replace(r'[^a-zA-Z0-9_]', '', regex=True)
)

#Removing Duplicate rows
duplicate_count = data.duplicated().sum()
print(f"Number of duplicate rows: {duplicate_count}")

# Display duplicate rows (optional)
duplicates = data[data.duplicated()]
print(duplicates.head())

# Remove duplicate rows
df = data.drop_duplicates()

#Remove Duplicate Columns
duplicate_cols = data.columns[data.columns.duplicated()]

print("Duplicate column names:")
print(list(duplicate_cols))

#Checking for missing values
import pandas as pd
import numpy as np

# Load dataset
data= pd.read_csv("C:/Users/manoj/OneDrive/Desktop/Project-DA/DataCoSupplyChainDataset.csv",encoding_errors='ignore')

# Check missing values
print("Missing Values Before Imputation:")
print(data.isnull().sum())

#Filling Missing values with NA
data["Order Zipcode"]=data["Order Zipcode"].fillna("NA")

#Central Tendency

import pandas as pd
import numpy as np

# Select numerical columns
num_cols = data.select_dtypes(include=np.number)

#select numeric columns
num_cols = data[["Days for shipping (real)", "Days for shipment (scheduled)", "Benefit per order", "Sales per customer","Late_delivery_risk", "Order Item Discount", "Order Item Discount Rate", "Order Item Product Price", "Order Item Profit Ratio", "Order Item Quantity", "Sales","Order Item Total", "Order Profit Per Order", "Product Price"   ]]


# Central tendency measures
central_tendency = pd.DataFrame({
    'Mean': num_cols.mean(),
    'Median': num_cols.median(),
    'Mode': num_cols.mode().iloc[0]
})

print(central_tendency)

# Save results
central_tendency.to_csv("central_tendency_report.csv")

print("Central tendency measures calculated successfully!")

#Dispersion
# Select numerical columns
num_cols = data.select_dtypes(include=np.number)

# Calculate dispersion measures
dispersion = pd.DataFrame({
    'Range': num_cols.max() - num_cols.min(),
    'Variance': num_cols.var(),
    'Std_Deviation': num_cols.std(),
    'Q1': num_cols.quantile(0.25),
    'Q3': num_cols.quantile(0.75)
})

# Calculate IQR
dispersion['IQR'] = dispersion['Q3'] - dispersion['Q1']

print(dispersion)

# Save report
dispersion.to_csv("dispersion_report.csv")


#Skewness
import pandas as pd
import numpy as np

# Load dataset
data= pd.read_csv("C:/Users/manoj/OneDrive/Desktop/Project-DA/DataCoSupplyChainDataset.csv",encoding_errors='ignore')


# Select numerical columns
num_cols = data.select_dtypes(include=np.number)

#select numeric columns
num_cols= data[["Days for shipping (real)", "Days for shipment (scheduled)", "Benefit per order", "Sales per customer","Late_delivery_risk", "Order Item Discount", "Order Item Discount Rate", "Order Item Product Price", "Order Item Profit Ratio", "Order Item Quantity", "Sales","Order Item Total", "Order Profit Per Order", "Product Price"   ]]

# Calculate skewness
skewness = num_cols.skew()

print(skewness)

# Save report
skewness.to_csv("skewness_report.csv", header=['Skewness'])

print("Skewness report saved successfully!")

#Density plot

import matplotlib.pyplot as plt
import seaborn as sns

for col in num_cols.columns:
    plt.figure(figsize=(8, 4))

    sns.kdeplot(data[col].dropna(), fill=True, bw = 0.7)

    skew = data[col].skew()

    plt.title(f"{col} | Skewness = {skew:.2f}")
    plt.xlabel(col)
    plt.ylabel("Density")

    plt.savefig(f"{col}_skewness_density.png",
                dpi=300,
                bbox_inches='tight')

    plt.show()

#Krutosis

num_cols = data.select_dtypes(include=np.number)

#select numeric columns
num_cols = data[["Days for shipping (real)", "Days for shipment (scheduled)", "Benefit per order", "Sales per customer","Late_delivery_risk", "Order Item Discount", "Order Item Discount Rate", "Order Item Product Price", "Order Item Profit Ratio", "Order Item Quantity", "Sales","Order Item Total", "Order Profit Per Order", "Product Price"   ]]


# Calculate kurtosis
kurtosis_report = pd.DataFrame({
    'Column': num_cols.columns,
    'Kurtosis': num_cols.kurt().values
})

print(kurtosis_report)

# Save report
kurtosis_report.to_csv("kurtosis_report.csv", index=False)

#Density Ploting
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folder for plots
os.makedirs("kurtosis_density_plots", exist_ok=True)

for col in num_cols.columns:

    plt.figure(figsize=(8, 5))

    sns.kdeplot(data[col].dropna(), fill=True, color='skyblue', warn_singular=False, bw = 0.7)

    kurt = data[col].kurt()

    plt.title(f"{col}\nKurtosis = {kurt:.2f}")
    plt.xlabel(col)
    plt.ylabel("Density")

    # Save plot
    plt.savefig(
        f"kurtosis_density_plots/{col}_kurtosis.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

print("Density plots saved successfully!")

#Correlation

num_df = data.select_dtypes(include=np.number)

#select numeric columns
num_df = data[["Days for shipping (real)", "Days for shipment (scheduled)", "Benefit per order", "Sales per customer","Late_delivery_risk", "Order Item Discount", "Order Item Discount Rate", "Order Item Product Price", "Order Item Profit Ratio", "Order Item Quantity", "Sales","Order Item Total", "Order Profit Per Order", "Product Price"   ]]

# Correlation matrix
corr_matrix = num_df.corr()

print(corr_matrix)

# Save report
corr_matrix.to_csv("correlation_matrix.csv")

#Scatter Plot

num_cols = data.select_dtypes(include=np.number).columns

#select numeric columns
num_cols = data[["Days for shipping (real)", "Days for shipment (scheduled)", "Benefit per order", "Sales per customer","Late_delivery_risk", "Order Item Discount", "Order Item Discount Rate", "Order Item Product Price", "Order Item Profit Ratio", "Order Item Quantity", "Sales","Order Item Total", "Order Profit Per Order", "Product Price"   ]]


os.makedirs("scatter_plots", exist_ok=True)

for i in range(len(num_cols)):
    for j in range(i + 1, len(num_cols)):

        plt.figure(figsize=(8, 5))

        sns.scatterplot(
            x=data[num_cols[i]],
            y=data[num_cols[j]]
        )

        plt.title(f"{num_cols[i]} vs {num_cols[j]}")

        plt.savefig(
            f"scatter_plots/{num_cols[i]}_vs_{num_cols[j]}.png",
            dpi=300,
            bbox_inches='tight'
        )

        plt.show()
        plt.close()
        
print("Scatter plots saved successfully!")


plt.scatter(x = num_cols["Sales"],
            y = num_cols["Sales per customer"])
plt.show()


plt.scatter(y = num_cols["Sales"],
            x = num_cols["Order Item Profit Ratio"])
plt.show()


#Outliers
import pandas as pd
import numpy as np

data= pd.read_csv("C:/Users/manoj/OneDrive/Desktop/Project-DA/DataCoSupplyChainDataset.csv",encoding_errors='ignore')

num_cols = data.select_dtypes(include=np.number).columns

#select numeric columns
num_cols = data[["Days for shipping (real)", "Days for shipment (scheduled)", "Benefit per order", "Sales per customer","Late_delivery_risk", "Order Item Discount", "Order Item Discount Rate", "Order Item Product Price", "Order Item Profit Ratio", "Order Item Quantity", "Sales","Order Item Total", "Order Profit Per Order", "Product Price"   ]]

 
for col in num_cols:
 
    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)
 
    IQR = Q3 - Q1
 
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
 
    outliers = data[
        (data[col] < lower_bound) |
        (data[col] > upper_bound)
    ]
 
print(f"\n{col}")
print(f"Number of Outliers: {len(outliers)}")


#Create an Outlier Summary Report

outlier_report = []
 
for col in num_cols:
 
    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)
 
    IQR = Q3 - Q1
 
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
 
    count = ((data[col] < lower) |
             (data[col] > upper)).sum()
 
    outlier_report.append([col, count])
 
outlier_df = pd.DataFrame(
    outlier_report,
    columns=['Column', 'Outlier_Count']
)
 
print(outlier_df)
 
outlier_df.to_csv(
'outlier_report.csv',
index=False
)

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(12,6))

sns.barplot(
    data=outlier_df,
    x='Column',
    y='Outlier_Count'
)

plt.xticks(rotation=90)
plt.title('Outlier Count by Feature')

plt.tight_layout()
plt.savefig(
    'outlier_count_summary.png',
    dpi=300
)

plt.show()

#Importing CSV file to SQL
import pandas as pd
from sqlalchemy import create_engine
pip install pymysql

# Read CSV file
df = pd.read_csv(
    r"C:/Users/manoj/OneDrive/Desktop/Project-DA/DataCoSupplyChain_Cleaned.csv",
    encoding='latin1'
)

# MySQL connection
username = "root"
password = "1234"
host = "localhost"
port="3306"
database = "dataco"

engine = create_engine(
    f"mysql+pymysql://{"root"}:{1234}@{"localhost"}:{3306}/{"dataco"}"
)

# Import dataset into MySQL
df.to_sql(
    name='dataco_supplychain',
    con=engine,
    if_exists='replace',   # replace existing table
    index=False      # useful for large files
)

print("Dataset imported successfully!")






import pandas as pd

df = pd.read_csv(
    r"C:/Users/manoj/OneDrive/Desktop/Project-DA/DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

print(df["shipping_date_dateorders"].head(10).to_string(index=False))
    
print(df["order_date_dateorders"].head(10).to_string(index=False))   
    
print(df[["shipping_date_dateorders", "order_date_dateorders"]].dtypes)

df["shipping_date_dateorders"] = df["shipping_date_dateorders"].astype(str).str.strip()

df["order_date_dateorders"] = df["order_date_dateorders"].astype(str).str.strip()

print(df["shipping_date_dateorders"].head(10).to_string(index=False))   

print(df["shipping_date_dateorders"].value_counts().head(15))    

print(df["shipping_date_dateorders"].head(30).to_string(index=False))

print(df.loc[0, [
    "order_date_dateorders",
    "shipping_date_dateorders",
    "days_for_shipping_real",
    "days_for_shipment_scheduled"
]])
    
    
print(df.loc[0, [
    "order_date_dateorders",
    "shipping_date_dateorders",
    "days_for_shipping_real",
    "days_for_shipment_scheduled"
]])

print(df.loc[0, [
    "order_date_dateorders",
    "shipping_date_dateorders",
    "days_for_shipping_real",
    "days_for_shipment_scheduled"
]])

df["shipping_date_dateorders"] = pd.to_datetime(
    df["shipping_date_dateorders"],
    format="mixed",
    errors="coerce"
)

df["order_date_dateorders"] = pd.to_datetime(
    df["order_date_dateorders"],
    format="mixed",
    errors="coerce"
)

print(df[["shipping_date_dateorders", "order_date_dateorders"]].dtypes)

print("Missing shipping dates:",
      df["shipping_date_dateorders"].isna().sum())

print("Missing order dates:",
      df["order_date_dateorders"].isna().sum())

print(df[["shipping_date_dateorders", "order_date_dateorders"]].head())
print(df.columns.tolist())





import pandas as pd

# Read file
df = pd.read_csv(
    r"C:/Users/manoj/OneDrive/Desktop/Project-DA/DataCoSupplyChainDataset.csv",
    encoding='latin1'
)

# Convert shipping date column to datetime
df['shipping date (DateOrders)'] = pd.to_datetime(
    df['shipping date (DateOrders)'],
    format='%m-%d-%Y %H:%M'
)

# Check datatype
print(df['shipping date (DateOrders)'].dtype)

df['shipping date (DateOrders)'] = pd.to_datetime(
    df['shipping date (DateOrders)'],
    format='mixed'
)

df.to_csv(r"C:\Users\manoj\OneDrive\Desktop\DataCoSupplyChain_Cleaned.csv", index=False)


import pandas as pd

# Convert both columns to datetime
df['order date (DateOrders)'] = pd.to_datetime(
    df['order date (DateOrders)'],
    errors='coerce'
)

df['shipping date (DateOrders)'] = pd.to_datetime(
    df['shipping date (DateOrders)'],
    errors='coerce'
)

# Verify datatypes
print(df[['order date (DateOrders)', 'shipping date (DateOrders)']].dtypes)
df.to_csv(r"C:\Users\manoj\OneDrive\Desktop\DataCoSupplyChain_Cleaned.csv", index=False)
