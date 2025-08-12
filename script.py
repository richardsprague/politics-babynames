import os
import zipfile
import requests
import pandas as pd
from io import StringIO

# State party winners: 'R' for Republican (Trump), 'D' for Democrat (Harris)
# Based on 2024 election results from presidency.ucsb.edu
state_party = {
    'AL': 'R', 'AK': 'R', 'AZ': 'R', 'AR': 'R', 'CA': 'D',
    'CO': 'D', 'CT': 'D', 'DE': 'D', 'DC': 'D', 'FL': 'R',
    'GA': 'R', 'HI': 'D', 'ID': 'R', 'IL': 'D', 'IN': 'R',
    'IA': 'R', 'KS': 'R', 'KY': 'R', 'LA': 'R', 'ME': 'D',
    'MD': 'D', 'MA': 'D', 'MI': 'R', 'MN': 'D', 'MS': 'R',
    'MO': 'R', 'MT': 'R', 'NE': 'R', 'NV': 'R', 'NH': 'D',
    'NJ': 'D', 'NM': 'D', 'NY': 'D', 'NC': 'R', 'ND': 'R',
    'OH': 'R', 'OK': 'R', 'OR': 'D', 'PA': 'R', 'RI': 'D',
    'SC': 'R', 'SD': 'R', 'TN': 'R', 'TX': 'R', 'UT': 'R',
    'VT': 'D', 'VA': 'D', 'WA': 'D', 'WV': 'R', 'WI': 'R',
    'WY': 'R'
}

# Download and unzip SSA data if not present
data_url = 'https://www.ssa.gov/oact/babynames/namesbystate.zip'
zip_path = 'namesbystate.zip'
extract_dir = 'namesbystate'

if not os.path.exists(extract_dir):
    if os.path.exists(zip_path):
        print(f"Extracting data from {zip_path}...")
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(extract_dir)
        print("Data extracted successfully!")
    else:
        print(f"Please place the namesbystate.zip file in the current directory.")
        exit(1)

# Load data for year 2024
data = []
# Check if files are in a nested directory
data_dir = extract_dir
if os.path.exists(os.path.join(extract_dir, 'namesbystate')):
    data_dir = os.path.join(extract_dir, 'namesbystate')

for file in os.listdir(data_dir):
    if file.endswith('.TXT'):
        state = file[:2].upper()
        if state in state_party:  # Skip territories if any
            with open(os.path.join(data_dir, file), 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if len(parts) == 5 and parts[2] == '2024':
                        file_state, sex, year, name, count = parts
                        data.append([state, sex, int(year), name.title(), int(count)])

df = pd.DataFrame(data, columns=['state', 'sex', 'year', 'name', 'count'])

# Aggregate counts by state and name (combine sexes)
agg_df = df.groupby(['state', 'name'])['count'].sum().reset_index()

# Total births per state
total_births = agg_df.groupby('state')['count'].sum().to_dict()

# Compute rate: count / total_births[state]
agg_df['rate'] = agg_df['count'] / agg_df['state'].map(total_births)

# Filter names in at least 10 states
name_state_counts = agg_df.groupby('name')['state'].nunique()
valid_names = name_state_counts[name_state_counts >= 10].index

def get_political_leaning(input_name):
    name = input_name.title()
    if name not in valid_names:
        return f"{name} not found in ≥10 states for 2024."
    
    name_df = agg_df[agg_df['name'] == name].copy()
    name_df['volume'] = name_df['count']  # For tie-breaking
    
    # Sort: descending rate, then descending volume
    top_states = name_df.sort_values(by=['rate', 'volume'], ascending=False).head(10)['state'].tolist()
    
    # Count D/R
    d_count = sum(1 for s in top_states if state_party.get(s) == 'D')
    r_count = sum(1 for s in top_states if state_party.get(s) == 'R')
    
    return f"{name}: Democratic states: {d_count}, Republican states: {r_count} (among top 10 popularity states)."

# Interactive loop
print("Enter a name to check (or 'quit' to exit):")
while True:
    user_input = input().strip()
    if user_input.lower() == 'quit':
        break
    print(get_political_leaning(user_input))