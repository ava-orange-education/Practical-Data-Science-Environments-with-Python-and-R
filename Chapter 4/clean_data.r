# Importing a CSV file
df <- read.csv('data/sample_data.csv')

# Removing rows with any missing values
df <- na.omit(df)

# Replacing NA with a specific value
df[is.na(df)] <- 0

# Filling NA using the previous value (forward fill)
library(zoo)
df <- na.locf(df)

# To check if the data frame has any NULL values 
print(any(is.na(df)))
# Getting the value of 1st row and column
print(df[1, 1]) 

# Replace the value at the first row and first column with NA 
df[1, 1] <- NA 

# Check if there are any NA values in the dataframe 
print(any(is.na(df)))

# Identify columns with NA values
null_columns <- names(df)[apply(df, 2, function(x) any(is.na(x)))]

# Print the column names with NA values
print(null_columns)

# Handling bad data formats
# Load the required library
library(lubridate)

# Add a new column with the current date
df$Today_Date <- format(Sys.Date(), "%Y-%m-%d")

# Display the first few rows of the dataframe
head(df)

typeof(df$Today_Date)

# To convert the column back to date format 

df$Today_Date <- as.Date(df$Today_Date, format = "%Y-%m-%d")

# Fixing a bad character in the data frame. 

# Assign the string 'New&York' to the School_City column
df$School_City <- 'New&York'
# Replace '&' with a space in the School_City column 
df$School_City <- gsub('&', ' ', df$School_City) 

# Display the updated dataframe
print(df)

# Handling outliers
# Load the required library
library(ggplot2)

# Create the histogram with density (KDE) plot
ggplot(df, aes(x = GPA)) +
geom_histogram(bins = 5, fill = "skyblue", color = "black", alpha = 0.7) +  
# Histogram
geom_density(aes(y = ..count..), color = "red", size = 1) +                 
ggtitle("Distribution of GPA") +                                             # Title
xlab("GPA") +                                                                # X-axis label
ylab("Frequency") +                                                          # Y-axis label
theme_minimal()                                                              # Minimal theme

# Convert the GPA column to a numeric vector
gpa <- as.numeric(df$GPA)

# Append the value 8 to the GPA vector
gpa <- c(gpa, 8)

# Create a boxplot
boxplot(gpa, main = "Boxplot of GPA", ylab = "GPA")