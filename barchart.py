import pandas as pd
import matplotlib.pyplot as plt
import textwrap

def plot_horizontal_bar_chart(df, output_file):
    df_sorted = df.sort_values('Count', ascending=True)

    def wrap_labels(labels, width):
        return ['\n'.join(textwrap.wrap(label, width)) for label in labels]

    wrapped_labels = wrap_labels(df_sorted['Method'], 20)


    fig, ax = plt.subplots(figsize=(5, 7)) 

    bars = ax.barh(df_sorted['Method'], df_sorted['Count'], color='#636EFA') 
    ax.set_xlabel('Count', fontsize=14, fontweight='bold')  
    ax.set_ylabel('Method', fontsize=14, fontweight='bold') 

    ax.set_yticklabels(wrapped_labels, fontsize=10, fontweight='bold')

    plt.xticks(fontsize=10, fontweight='bold')


    ax.xaxis.grid(True, linestyle='--', alpha=0.6) 

    plt.tight_layout()

    plt.savefig(output_file, dpi=1000, bbox_inches='tight')



