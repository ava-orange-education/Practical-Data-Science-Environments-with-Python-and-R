import pandas as pd

# Importing a CSV file
try:
    df = pd.read_csv('data/sample_data.csv')
Except FileNotFoundError:
    print("File not found. Check file path.")


# No null values
df.isnull().values.any()

df.iat[0,0]
#It would return the Value of the cell at 0,0 which is 1001

import numpy as np 
df.iat[0,0] = np.nan
# Then re-run the above command again to check if there is indeed a NULL value in the Data Frame 
df.isnull().values.any()


#The following code returns the column names that contain missing values.

null_columns = df.columns[df.isnull().any()]
print(null_columns)

# Drop rows with missing values
df.dropna(inplace=True)

# Fill missing values with a specific value
df.fillna(0, inplace=True)

# Fill missing values using forward fill
df.fillna(method='ffill', inplace=True)

#count the number of rows in the data frame 
df.shape[0]
# You should get 2392
# remove the row that has the missing value 
df.dropna(inplace = True)
df.shape[0]
# You should get 2391
#You can also run the isnull() command again to see if it is False now
df.isnull().values.any()

# Handling bad data

from datetime import datetime
df['Today_Date'] = datetime.today().strftime('%Y-%m-%d')
df.head()
print(df['Today_Date'].dtype)

# Convert to datetime format
df['Today_Date'] = pd.to_datetime(df['Today_Date'], errors='coerce')
print(df['Today_Date'].dtype)

# Handling special characters
df['School_City'] = 'New&York'
df['School_City'] = df['School_City'].str.replace('&', ' ', regex=True)

# Handling outliers
# Let’s check the distribution of GPA in our dataset. 
plt.figure(figsize=(8, 5))
sns.histplot(df['GPA'], bins=5, kde=True)
plt.title('Distribution of GPA')
plt.xlabel('GPA')
plt.ylabel('Frequency')
plt.show()

plt.figure(figsize=(8, 5))
# Create a box plot
plt.boxplot(df['GPA'])
# Show the plot
plt.title('Box Plot with Percentiles')
plt.show()



