import pandas as pd
from src.data_loader import generate_large_dataset
from src.data_cleaning import clean_data
from src.analysis import calculate_percentage
from src.visualization import plot_bar

# Step 1: Generate dataset
generate_large_dataset(50000)

# Step 2: Load data
df = pd.read_csv('data/poll_data.csv')

# Step 3: Clean data
df = clean_data(df)

# Step 4: Analyze
result = calculate_percentage(df)

# Step 5: Save output
result.to_csv('outputs/summary.csv', index=False)

# Step 6: Visualization
plot_bar(result)

print("Project executed successfully!")