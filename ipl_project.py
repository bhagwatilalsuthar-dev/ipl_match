import pandas as pd
import numpy as np

# # STEP 1: Load dataset
df = pd.read_csv("ipl_match_data.csv")
# Missing values check
# print(df.isnull().sum())

# Step 2: Winner,player_of_match,umpire3,city column ko string me convert karo
df[['winner','player_of_match','umpire3','city']] = df[['winner','player_of_match','umpire3','city']].astype(str)

# Step 3: Sab possible blank values ko NaN banao
df[['winner','player_of_match','umpire3','city']] =df[['winner','player_of_match','umpire3','city']].replace([
    'nan', 'NaN', 'None', 'null', '', ' '
], np.nan)

# Step 4: Fill missing values
df[['winner','player_of_match','umpire3','city']]= df[['winner','player_of_match','umpire3','city']].fillna("No Result")

# # Convert date
df['date'] = pd.to_datetime(df['date'])

# # # Remove duplicates
df.drop_duplicates(inplace=True)

# Matches per City
city_matches = df['city'].value_counts()
print(city_matches)


# # Player of the Match Analysis
pom = df['player_of_match'].value_counts()
print(pom.head(10))

# # Win Type Analysis
win_runs = df[df['win_by_runs'] > 0]
win_wickets = df[df['win_by_wickets'] > 0]

print("Wins by Runs:", len(win_runs))
print("Wins by Wickets:", len(win_wickets))

# # Season Wise Matches
season_matches = df['season'].value_counts().sort_index()
print(season_matches)

output_path = "ipl_match_data.csv"
df.to_csv(output_path, index=False)
print(f"\n✅ Cleaned data saved at: {output_path}")