import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

def plot_stacked_bar(df, output_file):
    """
    Plots a normalized stacked bar chart from a given DataFrame and saves it to a file.
    
    Parameters:
    df (pandas.DataFrame): DataFrame containing the data to plot.
    output_filename (str): Path and name of the file to save the figure.
    """
    # Ensure the 'Criteria' column is set as the index
    if 'Criteria' in df.columns:
        df.set_index('Criteria', inplace=True)
    
    # Convert all data to numeric, treating non-numeric as NaN
    df = df.apply(pd.to_numeric, errors='coerce')

    # Drop rows where all elements are NaN
    df.dropna(how='all', inplace=True)

    # Transpose the DataFrame for easier plotting
    df_transposed = df.transpose()

    # Normalize the data so that each column adds up to 1
    df_normalized = df_transposed.div(df_transposed.sum(axis=1), axis=0)

    colors = ["#FB0D0D", "#00CC96", "#FF6692", "#AB63FA", "#636EFA", "#19D3F3", "#EF553B", "#B6E880", "#FF97FF", "#FECB52"]
    cmap = LinearSegmentedColormap.from_list("custom", colors, N=256)
    
    # Plotting
    plt.figure(figsize=(12, 6))
    ax = df_normalized.plot(kind='bar', stacked=True, colormap=cmap, ax=plt.gca())
    ax.set_xlabel("References", fontsize=16, weight='bold')
    plt.legend(title='Criteria', bbox_to_anchor=(1, 1), loc='upper left')

    # Set the y-axis to display percentage
    ax.set_ylim(0, 1)
    ax.set_yticklabels(['{:.0%}'.format(x) for x in ax.get_yticks()])

    # Improve layout
    plt.tight_layout()

    # Save the figure
    plt.savefig(output_file, dpi=1000, bbox_inches='tight')
   