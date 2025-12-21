import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import textwrap
import plotly.express as px
from matplotlib.ticker import FuncFormatter

def plot_radar_chart(df, scenarios, ylim, type, output_file, anchor=(1.3, 1.3)):
    # Map of indicator categories to their respective colors
    indicator_colors = {
        'Economic': "#1f77b4",
        'Environmental': '#2ca02c',
        'Risk & Safety': '#ff7f0e',
        'Social': '#d62728',
        'Technical': '#9467bd' 
    }
    
    # Mapping of indicators directly to colors
    criteria_colors = {
        'area': indicator_colors['Technical'],
        'DEM': indicator_colors['Technical'],
        'annual capital income': indicator_colors['Economic'],
        'distance to main road': indicator_colors['Economic'],
        'distance to railway': indicator_colors['Economic'],
        'distance to transmission grid': indicator_colors['Economic'],
        'impact on local economy': indicator_colors['Economic'],
        'initial investment cost': indicator_colors['Economic'],
        'LCOE': indicator_colors['Economic'],
        'LCOH': indicator_colors['Economic'],
        'new feeder cost': indicator_colors['Economic'],
        'operation and maintenance cost': indicator_colors['Economic'],
        'payback period': indicator_colors['Economic'],
        'solvency': indicator_colors['Economic'],
        'acoustic impact': indicator_colors['Environmental'],
        'bird coordination': indicator_colors['Environmental'],
        'carbon emission reduction': indicator_colors['Environmental'],
        'distance to water bodies': indicator_colors['Environmental'],
        'ecological influence': indicator_colors['Environmental'],
        'energy efficiency': indicator_colors['Environmental'],
        'visual impact': indicator_colors['Environmental'],
        'water storage': indicator_colors['Environmental'],
        'distance for safety': indicator_colors['Risk & Safety'],
        'economic risk': indicator_colors['Risk & Safety'],
        'equipment risk': indicator_colors['Risk & Safety'],
        'grid integration risk': indicator_colors['Risk & Safety'],
        'natural disaster risk': indicator_colors['Risk & Safety'],
        'access to capable manpower': indicator_colors['Social'],
        'electricity demand': indicator_colors['Social'],
        'employment demand': indicator_colors['Social'],
        'government support': indicator_colors['Social'],
        'legal and regulation compliance': indicator_colors['Social'],
        'population': indicator_colors['Social'],
        'potential hydrogen demand': indicator_colors['Social'],
        'power supply stability': indicator_colors['Social'],
        'public acceptance': indicator_colors['Social'],
        'rate of industrial development': indicator_colors['Social'],
        'technology innovation promotion': indicator_colors['Social'],
        'traffic condition': indicator_colors['Social'],
        'annual energy production': indicator_colors['Technical'],
        'average air temperature': indicator_colors['Technical'],
        'average daily precipitation': indicator_colors['Technical'],
        'average wind speed': indicator_colors['Technical'],
        'capacity factor': indicator_colors['Technical'],
        'clearness index': indicator_colors['Technical'],
        'optimum tilt angle': indicator_colors['Technical'],
        'relative humidity': indicator_colors['Technical'],
        'solar irradiation': indicator_colors['Technical'],
        'resource potential': indicator_colors['Technical'],
    }

    # Get Plotly colors for scenarios
    plotly_colors = px.colors.qualitative.Plotly
    colors = [plotly_colors[i % len(plotly_colors)] for i in range(len(scenarios))]
    
    # Create a radar chart
    labels = df.index
    num_vars = len(labels)
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    angles += angles[:1]  # Close the circle
    
    fig, ax = plt.subplots(figsize=(7, 7), subplot_kw=dict(polar=True))
    
    # Helper function to create a radar chart
    def add_to_radar(angle, values, color, label):
        ax.fill(angle, values, color=color, alpha=0.25)
        ax.plot(angle, values, color=color, linewidth=2, label=label)
    
    # Plot each scenario
    for i, scenario in enumerate(scenarios):
        values = df[scenario].values.flatten().tolist() + [df[scenario].values.flatten()[0]]
        add_to_radar(angles, values, colors[i], scenario)
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels([])
    
    # Simplify label rotation logic and correct implementation
    wrap_width = 10
    for label, angle in zip(labels, angles[:-1]):
        wrapped_label = textwrap.fill(label, wrap_width)  # Wrap the label text
        ha = 'right' if np.cos(angle) < 0 else 'left'
        va = 'center' if np.sin(angle) else 'bottom'
        rotation = np.degrees(angle)
        if 90 < rotation <= 270:
            rotation -= 180

        
        # Choose the correct dictionary based on the type
        if type == "indicator":
            text_color = indicator_colors[label]
        elif type == "criteria":
            text_color = criteria_colors[label]
        
        ax.text(angle, ylim * 1.1, wrapped_label , color=text_color, horizontalalignment=ha, verticalalignment=va, rotation=rotation,
                fontsize=10, rotation_mode='anchor')
        
        ystep = ylim / 4
        
    ax.tick_params(axis='y', labelsize=8)
    ax.set_yticks(np.arange(0, ylim , ystep))
    ax.set_ylim(0, ylim)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: '{:.0%}'.format(y)))
    ax.tick_params(axis='y', labelsize=8)
    ax.legend(loc='upper right', bbox_to_anchor=anchor, fontsize=14)
    plt.subplots_adjust(top=0.85, bottom=0.15)
    plt.tight_layout()
    plt.savefig(output_file, format="PNG", bbox_inches='tight', dpi=1000)
    plt.show()
    