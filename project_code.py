# %%
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')


# %%
df= pd.read_csv('database\ESG_Data.csv', parse_dates=['Date'])

# %%
df

# %% [markdown]
# Data Examination

# %%
# check the basic structure
print(f'Dataset shape: {df.shape}')

print(f'Date Range: {df['Date'].min()} to {df['Date'].max()}\n')

print(f'Dataset Info: {df.info()}')

# %% [markdown]
# Check for Duplicates

# %%
# check for duplicates
print(f'Duplicates : {df.duplicated().sum()}')

print (f'Key Duplicates: {df.duplicated(subset=['Date', 'Asset_ID']).sum()}')

# %%
# Get cardinality for all categorical columns
categorical_cols = df.select_dtypes(include=['object', 'category']).columns

categorical_cols.tolist()


# %%
#show all the categorical columns and for each of them, display the unique categories
for col in categorical_cols:
    print(f"{col}: {df[col].nunique()} unique values")


