import pandas as pd
from mpl_toolkits.mplot3d import Axes3D
import matplotlib.pyplot as plt
import plotly.express as px

# Load the dataset
df = pd.read_csv('most_streamed_spotify_songs_2024.csv')

# Display the first few rows of the dataframe
print(df.head())
To visualize the top 10 most-streamed songs, we can create a horizontal bar plot:
convert_to_float = ['All Time Rank','Spotify Streams', 'Spotify Playlist Count', 'Spotify Playlist Reach', 'YouTube Views', 
                    'YouTube Likes', 'TikTok Posts', 'TikTok Likes', 'TikTok Views', 'YouTube Playlist Reach', 'AirPlay Spins', 
                    'SiriusXM Spins', 'Deezer Playlist Reach', 'Pandora Streams', 'Pandora Track Stations', 'Soundcloud Streams', 'Shazam Counts']

df[convert_to_float] = df[convert_to_float].replace({',': ''}, regex=True).astype(float)

import matplotlib.pyplot as plt
import seaborn as sns

# Select the top 10 most streamed songs
top_10_songs = df.nlargest(10, 'Spotify Streams')

# Create the plot
plt.figure(figsize=(10, 6))
sns.barplot(x='Spotify Streams', y='Track', data=top_10_songs, palette='viridis')
plt.title('Top 10 Most Streamed Spotify Songs in 2024')
plt.xlabel('Number of Streams')
plt.ylabel('Track Name')

# Convert 'Release Date' to datetime format and extract the year
df['Release Date'] = pd.to_datetime(df['Release Date'])
df['Release Year'] = df['Release Date'].dt.year

# Create the scatter plot
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Release Year', y='Spotify Streams', data=df, hue='Release Year', palette='coolwarm', alpha=0.6)
plt.title('Streams by Release Year')
plt.xlabel('Release Year')
plt.ylabel('Number of Streams')
plt.show()

# Calculate cumulative streams over time
df_sorted = df.sort_values('Release Date')
df_sorted['Cumulative Streams'] = df_sorted['Spotify Streams'].cumsum()

# Create line plot
plt.figure(figsize=(10, 6))
sns.lineplot(x='Release Date', y='Cumulative Streams', data=df_sorted, color='green')
plt.title('Cumulative Streams Over Time')
plt.xlabel('Release Date')
plt.ylabel('Cumulative Streams')
plt.show()

# Explore distribution of streams
plt.figure(figsize=(10, 6))
sns.histplot(df['Spotify Streams'], kde=True, color='blue', bins=30)
plt.title('Distribution of Streams')
plt.xlabel('Number of Streams')
plt.ylabel('Frequency')
plt.show()

# Examine spread of streams
plt.figure(figsize=(10, 6))
sns.boxplot(x='Spotify Streams', data=df, color='orange')
plt.title('Boxplot of Streams')
plt.xlabel('Number of Streams')
plt.show()

# Pair plot to visualize relationships
sns.pairplot(df[['Spotify Streams', 'Release Year']], hue='Release Year', palette='viridis')
plt.suptitle('Pair Plot of Streams and Release Year', y=1.02)
plt.show()

# 3D scatter plot
fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')
ax.scatter(df['Release Year'], df['Spotify Streams'], df['Spotify Streams']**0.5, c=df['Spotify Streams'], cmap='viridis', s=50)
ax.set_xlabel('Release Year')
ax.set_ylabel('Streams')
ax.set_zlabel('Square Root of Streams')
plt.title('3D Scatter Plot of Streams')
plt.show()

# Interactive line plot
fig = px.line(df_sorted, x='Release Date', y='Cumulative Streams',
              title='Cumulative Streams Over Time',
              labels={'Release Date': 'Release Date', 'Cumulative Streams': 'Cumulative Streams'},
              template='plotly_dark')
fig.show()

# Bubble chart
fig = px.scatter(df, x='Release Year', y='Streams', size='Streams',
                 color='Artist', hover_name='Track Name',
                 title='Bubble Chart of Streams by Release Year',
                 labels={'Release Year': 'Release Year', 'Streams': 'Number of Streams'},
                 template='plotly')
fig.show()