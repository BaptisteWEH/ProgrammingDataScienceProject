# Member 3 Module — Query 3: Spatial Clustering
# Branch: feat/member3-spatial
# Contract: Preserve exact function signatures, # Function/# Input/# Output headers,
# and Plotly go.Figure return type for seamless integration into SoulezBarselo_notebook.ipynb.

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
# Uncomment when implementing:
# from sklearn.cluster import DBSCAN, KMeans


# Function for Query 3: Apply spatial clustering on flight departure coordinates or airport hubs
# Input: df (pandas DataFrame), eps_km (float, default 50.0), min_samples (int, default 100)
# Output: pandas DataFrame with cluster labels and cluster summary metrics
def query_3_spatial_clustering(df, eps_km=50.0, min_samples=100):
    # TODO (Member 3): Apply spatial clustering (e.g., DBSCAN with haversine metric on radians
    # using eps_km / 6371.0088, or K-Means on aggregated hubs). Drop NaNs if using latitude_2/longitude_2.
    # Return a DataFrame containing coordinates, cluster labels, and cluster summary metrics.
    raise NotImplementedError("Member 3: Implement query_3_spatial_clustering(df, eps_km, min_samples).")


# Function for visualizing Query 3 spatial clusters on an interactive European map
# Input: clustered_df (pandas DataFrame produced by query_3_spatial_clustering)
# Output: plotly.graph_objects.Figure
def plot_query_3(clustered_df):
    # TODO (Member 3): Build and return an interactive Plotly map figure
    # (e.g., px.scatter_map or px.scatter_geo centered on Europe) colored by cluster label.
    raise NotImplementedError("Member 3: Implement plot_query_3(clustered_df).")
