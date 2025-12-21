import pandas as pd
import plotly.graph_objects as go

def create_sankey_diagram(df, filename):
    # Calculate summed counts for source and target
    source_counts = df.groupby("Indicator")["COUNT of Count"].sum()
    target_counts = df.groupby("New Indicator")["COUNT of Count"].sum()

    # Append suffixes to differentiate nodes internally and incorporate counts into labels
    df['Source Label'] = df['Indicator'].map(lambda x: f"{x} ({source_counts[x]})")
    df['Target Label'] = df['New Indicator'].map(lambda x: f"{x} ({target_counts[x]})")

    # Map nodes to unique indices
    nodes = pd.concat([df['Source Label'], df['Target Label']]).unique()
    node_dict = {node: i for i, node in enumerate(nodes)}

    # Prepare display labels
    display_labels = nodes

    # Define a base set of colors and repeat them if necessary
    base_colors = [
        '#7F3C8D', '#11A579', '#3969AC', '#F2B701', '#E73F74', '#80BA5A', 
        '#E68310', '#008695', '#CF1C90', '#f97b72', '#4b4b8f', '#FFD700', '#00008B'
    ]
    colors = [base_colors[i % len(base_colors)] for i in range(len(node_dict))]

    # Convert hex colors to rgba for transparency
    def hex_to_rgba(hex, alpha=0.5):
        hex = hex.lstrip('#')
        return f"rgba({int(hex[:2], 16)}, {int(hex[2:4], 16)}, {int(hex[4:6], 16)}, {alpha})"

    rgba_colors = [hex_to_rgba(color) for color in colors]

    # Prepare link data
    links = {
        'source_id': [node_dict[src] for src in df['Source Label']],
        'target_id': [node_dict[trg] for trg in df['Target Label']],
        'count': df['COUNT of Count'].tolist(),
        'color': [rgba_colors[node_dict[src]] for src in df['Source Label']]  # Assign colors based on source node
    }

    # Create the Sankey diagram
    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15,
            thickness=20,
            line=dict(color="black", width=0.5),
            label=[label for label in display_labels],
            color=rgba_colors
        ),
        link=dict(
            source=links['source_id'],
            target=links['target_id'],
            value=links['count'],
            color=links['color'],
            hovertemplate='Value: %{value}<extra></extra>'
        )
    )])
    fig.add_annotation(
    x=0, y=1.12,  # Position near the top-left
    text="Criteria from Literature", 
    showarrow=False,
    font=dict(size=22, color='black', family='Arial Black')
)

    fig.add_annotation(
        x=1, y=1.12,  # Position near the top-right
        text="Updated Criteria", 
        showarrow=False,
        font=dict(size=22, color='black', family='Arial Black')
    )

    fig.update_layout(
        font=dict(size=20, color='black', family='Arial')  # Adjust font properties if necessary
    )


    fig.write_html(f'{filename}.html')
    print(f"Saved {filename}.html")

# df_sankey_refined = pd.read_excel('data\data.xlsx', header=0, dtype={'Citation': str}, sheet_name="sankey_refined")
# df_sankey_original = pd.read_excel('data\data.xlsx', header=0, dtype={'Citation': str}, sheet_name="sankey_original")
# create_sankey_diagram(df_sankey_refined)
# create_sankey_diagram(df_sankey_original)