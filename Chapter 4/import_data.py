import pandas as pd

# Importing a CSV file
try:
    df = pd.read_csv('data/sample_data.csv')
Except FileNotFoundError:
    print("File not found. Check file path.")
# Display the first few rows of the dataframe
df.head()

###########################################################

# Importing an Excel file
df = pd.read_excel('data/Data_SDG_India_Index_2020-21.xlsx')

# Display the first few rows
df.head()

###########################################################

# Importing an Excel file
df = pd.read_excel('data/Data_SDG_India_Index_2020-21.xlsx', sheet_name='SDG 2')

# Display the first few rows
df.head()

###########################################################

import sqlite3

# Connecting to the database
conn = sqlite3.connect('data/sample_database.db')

# Reading data from SQL
df = pd.read_sql_query("SELECT * FROM sample_table", conn)

# Closing the connection
conn.close()

# Displaying the data
print(df.head())

###########################################################

from sqlalchemy import create_engine

# Creating the engine
engine = create_engine('sqlite:///data/sample_database.db')

# Reading data from SQL
df = pd.read_sql("SELECT * FROM sample_table", con=engine)

# Displaying the data
df.head()

