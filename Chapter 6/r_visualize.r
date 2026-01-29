library(readr)
library(ggplot2)
library(dplyr)

# Load the dataset
df <- read_csv('most_streamed_spotify_songs_2024.csv')

# Display the first few rows of the dataframe
head(df)

# Select the top 10 most streamed songs
top_10_songs <- df %>%
  arrange(desc(`Spotify Streams`)) %>%
  slice(1:10)

# Create the plot
ggplot(top_10_songs, aes(x = `Spotify Streams`, y = reorder(`Track`, `Spotify Streams`))) +
  geom_bar(stat = 'identity', fill = 'steelblue') +
  labs(title = 'Top 10 Most Streamed Spotify Songs in 2024',
       x = 'Number of Streams',
       y = 'Track Name') +
  theme_minimal()

# Create histogram
ggplot(df, aes(x = `Spotify Streams`)) +
  geom_histogram(fill = 'blue', bins = 30, alpha = 0.7) +
  labs(title = 'Distribution of Streams',
       x = 'Number of Streams',
       y = 'Frequency') +
  theme_minimal()

# Create boxplot
ggplot(df, aes(x = "", y = `Spotify Streams`)) +
  geom_boxplot(fill = 'orange') +
  labs(title = 'Boxplot of Streams',
       x = '',
       y = 'Number of Streams') +
  theme_minimal()


