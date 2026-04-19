import pandas as pd
import numpy as np

def generate_large_dataset(rows=50000):
    np.random.seed(42)

    regions = ['Punjab', 'Delhi', 'Mumbai', 'Bangalore', 'Chennai', 'Kolkata']
    age_groups = ['18-25', '26-35', '36-50', '50+']
    genders = ['Male', 'Female']
    questions = [
        'Favorite App',
        'Payment Method',
        'Favorite Food',
        'Shopping Frequency'
    ]

    answers_dict = {
        'Favorite App': ['Instagram', 'WhatsApp', 'YouTube', 'Facebook'],
        'Payment Method': ['UPI', 'Cash', 'Card'],
        'Favorite Food': ['Pizza', 'Burger', 'Indian', 'Chinese'],
        'Shopping Frequency': ['Daily', 'Weekly', 'Monthly']
    }

    data = []

    for i in range(rows):
        q = np.random.choice(questions)
        ans = np.random.choice(answers_dict[q])

        data.append([
            i,
            pd.Timestamp('2024-01-01') + pd.to_timedelta(np.random.randint(0, 365), unit='d'),
            np.random.choice(regions),
            np.random.choice(age_groups),
            np.random.choice(genders),
            q,
            ans
        ])

    df = pd.DataFrame(data, columns=[
        'Respondent_ID', 'Date', 'Region', 'Age_Group', 'Gender', 'Question', 'Answer'
    ])

    df.to_csv('data/poll_data.csv', index=False)
    print("Dataset created with", len(df), "rows")

if __name__ == "__main__":
    generate_large_dataset()