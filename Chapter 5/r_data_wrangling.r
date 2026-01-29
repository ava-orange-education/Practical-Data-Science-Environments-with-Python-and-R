# Load required packages
library(dplyr)
library(gt)

df <- read.csv('C:/My Documents/Practical Data Science Environments for Beginners/Data/Most_Streamed_Spotify_Songs_2024.csv')

# Displaying the first few rows
head(df)

#Equivalent of.info() method that gives you column names and data types 
str(df)

# To see the total number of rows that are duplicated
sum(duplicated(df))

# Remove duplicate rows, keeping the first occurrence
df <- df[!duplicated(df), ]

colSums(is.na(df))
# Remove the 'TIDAL Popularity' column from the dataframe
df <- df[ , !(names(df) %in% 'TIDAL Popularity')]
# Remove multiple columns from the dataframe
df <- df[ , !(names(df) %in% c('Soundcloud Streams', 'SiriusXM Spins', 'Pandora Track Stations', 'Pandora Streams'))]
# Check the structure of the dataframe to confirm columns are removed
str(df)

# Convert the 'Release Date' column to the Date type
df$`Release Date` <- as.Date(df$`Release Date`, format="%Y-%m-%d")

# List of columns to convert to numeric
columns_list <- c('All Time Rank', 'YouTube Views', 'YouTube Likes', 'TikTok Posts', 'TikTok Likes', 'TikTok Views', 'YouTube Playlist Reach')

# Convert specified columns to numeric, coercing any invalid values to NA
df[columns_list] <- lapply(df[columns_list], function(x) as.numeric(as.character(x)))

# Check the structure of the dataframe
str(df)

result = df.groupby('Artist')['ISRC'].nunique().sort_values(ascending=False)

 # Convert to DataFrame with default index
result_df = result.reset_index() 

# Rename columns
result_df.columns = ['Artist', 'Unique ISRC Count'] 

# Styling pandas using 'Styler'  
styled_df = result_df.style.hide_index().background_gradient(cmap='Blues')
styled_df


# Group by 'Artist', count unique 'ISRC', and sort in descending order
result_df <- df %>%
  group_by(Artist) %>%
  summarise(`Unique ISRC Count` = n_distinct(ISRC)) %>%
  arrange(desc(`Unique ISRC Count`))

# Display result_df as a styled table using 'gt'
result_df <- result_df %>%
  mutate_all(~iconv(., from = "latin1", to = "UTF-8"))

# Ensure the column 'Unique ISRC Count' is numeric
result_df$`Unique ISRC Count` <- as.numeric(result_df$`Unique ISRC Count`)

# Define a gradient fill for the 'Unique ISRC Count' column using 'Blues'
result_df %>%
  gt() %>%
  data_color(
	columns = vars(`Unique ISRC Count`),
	colors = scales::col_numeric(
  	palette = c("white", "blue"),
  	domain = NULL
	)
  )

# Group by 'Artist' and 'Album Name', and count unique 'ISRC' values
result_df <- df %>%
group_by(Artist, Album.Name) %>%
summarise(`Unique ISRC Count` = n_distinct(ISRC)) %>%
arrange(desc(`Unique ISRC Count`))

# Group by 'Album Name' and 'Artist', and calculate unique ISRC count and average track score
result_df <- df %>%
  group_by(`Album.Name`, Artist) %>%
  summarise(
	`Unique ISRC Count` = n_distinct(ISRC),
	`Average Track Score` = mean(`Track.Score`, na.rm = TRUE)  # Calculate average track score
  ) %>%
  arrange(desc(`Unique ISRC Count`))  # Sort by 'Unique ISRC Count' in descending order

# Filtering and Subsetting
result_df <- df %>%
  group_by(`Explicit.Track`) %>%
  summarise(`Unique ISRC Count` = n_distinct(ISRC))  # Count unique ISRC values


# df is your dataframe and 'Explicit Track' is a numeric column

clean_tracks <- df %>%
  filter(`Explicit.Track` == 0) %>%
  mutate(row_num = row_number())  # Reset index manually in R (optional)

# View the result
head(clean_tracks)

# Filter for clean top tracks and select specific columns
clean_top_tracks <- df %>%
  filter(`Explicit.Track` == 0, `All.Time.Rank` <= 100) %>%
  select(ISRC, Track, `Album.Name`) %>%
  mutate(row_num = row_number())  # Reset index manually (optional)

# View the result
head(clean_top_tracks)

# Filter for tracks by specific artists and explicit track == 0
your_fav_tracks <- df %>%
  filter(`Explicit.Track` == 0, Artist %in% c('Billie Eilish', 'Taylor Swift')) %>%
  select(ISRC, Track, `Album.Name`) %>%
  mutate(row_num = row_number())  # Reset index manually (optional)

# View the result
head(your_fav_tracks)

# Merging and Joining
library(dplyr)

# Perform an inner join using dplyr
merged_df <- inner_join(your_fav_tracks, df, by = "ISRC")

# View the result
head(merged_df)

# merged_df is your dataframe from the previous inner join

merged_df <- merged_df %>%
# Drop columns 'Album Name_y' and 'Track_y'
  select(-`Album Name_y`, -`Track_y`) %>%
 
# Rename 'Album Name_x' to 'Album Name' and 'Track_x' to 'Track'
  rename(`Album Name` = `Album Name_x`, Track = `Track_x`)

# View the result
head(merged_df)
# Assuming your_fav_tracks and df are your dataframes
# Select 'ISRC' and 'Artist' columns from df and perform an inner join with your_fav_tracks
merged_df <- inner_join(your_fav_tracks, df %>% select(ISRC, Artist), by = "ISRC")

# Reset the index by adding row numbers as a new column (optional in R)
merged_df <- merged_df %>%
  mutate(index = row_number())  # Add an index column if needed

# View the result
head(merged_df)
