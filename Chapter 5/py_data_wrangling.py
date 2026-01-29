import pandas as pd

df = pd.read_csv('C:/My Documents/Practical Data Science Environments for Beginners/Data/Most_Streamed_Spotify_Songs_2024.csv', encoding='unicode_escape')

df.info()

# To see the total number of rows that are duplicated
df.duplicated().sum()

# DataFrame has 2 duplicate rows, visually see them using the below statement 
df[df.duplicated(keep=False)]

# To remove duplicates 
df.drop_duplicates(keep="first", inplace = True)

#Running a validation to check if the duplicate values are removed
df.duplicated().sum()

# Check for missing values in each column
df.isna().sum()

# Drop the 'TIDAL Popularity' column from the DataFrame
df.drop('TIDAL Popularity', axis=1, inplace=True)

df.drop(['Soundcloud Streams', 'SiriusXM Spins', 'Pandora Track Stations','Pandora Streams'], axis = 1, inplace = True) 

# To check if the columns are removed. 
df.info()

# Using errors='coerce' ensures that invalid values become NaT instead of throwing an error.
df['Release Date'] = pd.to_datetime(df['Release Date'], format='%Y-%m-%d', errors='coerce')

columns_list = ['All Time Rank', 'YouTube Views', 'YouTube Likes', 'TikTok Posts', 'TikTok Likes', 'TikTok Views', 'YouTube Playlist Reach']

# Convert specified columns to numeric, assigning them back to DataFrame
df[col_names] = df[col_names].apply(pd.to_numeric, errors='coerce')

# Now the columns in the original DataFrame df are numeric
df.info()

result = df.groupby(['Artist','Album Name'])['ISRC'].nunique().sort_values(ascending=False)
result_df = result.reset_index() 
result_df.columns = ['Artist','Album Name', 'Unique ISRC Count']  # Use
styled_df = result_df.style.hide(axis='index').background_gradient(cmap='Blues')
styled_df

result = df.groupby(['Album Name', 'Artist']).agg(
    unique_ISRC=('ISRC', 'nunique'),
    avg_track_score=('Track Score', 'mean')
)
result_sorted = result.sort_values(by='unique_ISRC', ascending=False)
result_df = result_sorted.reset_index() 
result_df.columns = ['Album Name','Artist', 'Unique ISRC Count',' Average Track Score']  
styled_df = result_df.style.hide(axis='index').background_gradient(cmap='Blues')
styled_df

# Filtering and Subsetting
result = df.groupby('Explicit Track')['ISRC'].nunique()
result.columns = ['Explicit Track', 'Unique ISRC Count']  
result 

clean_tracks = df[df['Explicit Track'] == 0]
clean_tracks = clean_tracks.reset_index() 
clean_tracks

# Convert 'All Time Rank' column to numeric, forcing errors='coerce' to handle any non-numeric values
df['All Time Rank'] = pd.to_numeric(df['All Time Rank'], errors='coerce')

# Now, apply filtering
clean_top_tracks = df[(df['Explicit Track'] == 0) & (df['All Time Rank'] <= 100)]
clean_top_tracks = clean_top_tracks[['ISRC','Track','Album Name']]
clean_top_tracks = clean_top_tracks.reset_index() 
clean_top_tracks

clean_top_tracks['Track'].nunique()

your_fav_tracks = df[(df['Explicit Track'] == 0) & (df['Artist'].isin(['Billie Eilish', 'Taylor Swift']))]
your_fav_tracks = your_fav_tracks[['ISRC','Track','Album Name']]
your_fav_tracks = your_fav_tracks.reset_index() 
your_fav_tracks

# Merging and Joining
merged_df = pd.merge(your_fav_tracks, df, on='ISRC', how='inner')
merged_df

merged_df = merged_df.drop(columns=['Album Name_y','Track_y'])
merged_df = merged_df.rename(columns={'Album Name_x': 'Album Name','Track_y' : 'Track'})
merged_df

merged_df = pd.merge(your_fav_tracks, df[['ISRC', 'Artist']], on='ISRC', how='inner')
merged_df.reset_index()
merged_df

