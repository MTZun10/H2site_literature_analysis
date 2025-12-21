import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from adjustText import adjust_text


def unique_citations(citation_string):
    try:

        citation_list = list(map(int, citation_string.split(',')))
    except AttributeError:
        citation_list = [citation_string] if isinstance(citation_string, int) else []
    return sorted(set(citation_list))

def compute_pagerank(df):
    df['Unique Citation'] = df['Citation'].apply(unique_citations)

    G = nx.DiGraph()

    for index, row in df.iterrows():
        G.add_node(row['Renamed Criteria'], new_indicator=row['New Indicator'])

    edges_data = []

    for i, row_i in df.iterrows():
        source = row_i['Renamed Criteria']
        citations_i = set(row_i['Unique Citation'])
        for j, row_j in df.iterrows():
            if i != j:
                target = row_j['Renamed Criteria']
                citations_j = set(row_j['Unique Citation'])
                common_citations = citations_i.intersection(citations_j)
                weight = len(common_citations)
                if weight > 0:
                    G.add_edge(source, target, weight=weight)
                    edges_data.append((source, target, weight))

    nstart = {node: 1.0 / len(G) for node in G}

    pagerank_scores = nx.pagerank(G, alpha=0.85, nstart=nstart, weight='weight', tol=1e-10)

    pagerank_df = pd.DataFrame(list(pagerank_scores.items()), columns=['Renamed Criteria', 'PageRank Score'])

    pagerank_df['New Indicator'] = df["New Indicator"]

    return pagerank_df, G



def visualize_network_graph(df, G, output_file):
    for index, row in df.iterrows():
        G.nodes[row['Renamed Criteria']]['new_indicator'] = row['New Indicator']

    color_map = {
        'Technical': "#636EFA",
        'Risk & Safety': "#EF553B",
        'Social': "#00CC96",
        'Economic': "#AB63FA",
        'Environmental': "#FF6692",
    }

    pos = nx.kamada_kawai_layout(G)


    plt.figure(figsize=(7, 7))

    pagerank_scores = nx.pagerank(G)

    node_sizes = [10000 * pagerank_scores[node] for node in G]

    node_colors = [color_map[G.nodes[node]['new_indicator']] for node in G]


    nodes = nx.draw_networkx_nodes(G, pos, node_size=node_sizes, node_color=node_colors, alpha=0.7)

    edges = nx.draw_networkx_edges(G, pos, arrowstyle='-|>', arrowsize=15, edge_color='gray', width=1.5, alpha=0.4)


    texts = []
    for node, (x, y) in pos.items():
        texts.append(plt.text(x, y, s=node, fontsize=14, ha='center', va='center'))


    adjust_text(texts, arrowprops=dict(arrowstyle='-', color='grey', lw=0.5))

    # Create a legend
    legend_handles = [mpatches.Patch(color=color, label=label) for label, color in color_map.items()]
    plt.legend(handles=legend_handles, title="Indicators", loc='upper left', bbox_to_anchor=(1, 1), fontsize = 14, title_fontsize = 14)

    
    plt.axis('off')  
    plt.gca().set_facecolor('white') 
    plt.savefig(output_file, format="PNG", bbox_inches='tight', dpi = 1000)


