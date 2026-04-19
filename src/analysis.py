def calculate_percentage(df):
    result = df.groupby(['Question', 'Answer']).size().reset_index(name='Count')
    result['Percentage'] = result.groupby('Question')['Count'].transform(lambda x: (x / x.sum()) * 100)
    return result