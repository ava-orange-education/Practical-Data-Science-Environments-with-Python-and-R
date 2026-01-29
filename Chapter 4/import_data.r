# Importing a CSV file
df <- read.csv('data/sample_data.csv')

# Displaying the first few rows
head(df)

###########################################################

# Example with parameters:
df <- read.csv('data/sample_data.csv', sep=';', header=TRUE, na.strings=c("NA", "--"))

# Displaying the first few rows
head(df)

###########################################################

library(readxl)

# Importing an Excel file
df <- read_excel('data/sample_data.xlsx', sheet = 'Sheet1')

# Displaying the first few rows
head(df)

###########################################################

# Example with SQLite:
library(DBI)
library(RSQLite)

# Connecting to the database
con <- dbConnect(SQLite(), 'data/sample_database.db')

# Reading data from SQL
df <- dbGetQuery(con, "SELECT * FROM sample_table")

# Closing the connection
dbDisconnect(con)

# Displaying the data
head(df)