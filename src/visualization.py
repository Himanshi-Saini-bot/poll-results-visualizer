import matplotlib.pyplot as plt

def plot_bar(df):
    for question in df['Question'].unique():
        subset = df[df['Question'] == question]

        plt.figure()
        plt.bar(subset['Answer'], subset['Percentage'])
        plt.title(question)
        plt.xticks(rotation=45)
        plt.savefig(f'images/{question}.png')
        plt.close()