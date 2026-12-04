# Member 2 Module — Query 2: Frequent Pattern Mining (Association Rules)
# Branch: feat/member2-fpm
# Contract: Preserve exact function signatures, # Function/# Input/# Output headers,
# and Plotly go.Figure return type for seamless integration into SoulezBarselo_notebook.ipynb.

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
# Uncomment when implementing:
# from mlxtend.frequent_patterns import fpgrowth, association_rules
# from mlxtend.preprocessing import TransactionEncoder


# Function for Query 2: Extract frequent itemsets and association rules from flight attributes
# Input: df (pandas DataFrame), min_support (float, default 0.01), min_confidence (float, default 0.5)
# Output: pandas DataFrame of association rules sorted by lift
def query_2_fpm(df, min_support=0.01, min_confidence=0.5):
    # TODO (Member 2): Encode each flight as a transaction (e.g., airline, typecode,
    # discretized duration_min bin, origin/destination), run FP-Growth or Apriori via mlxtend,
    # compute association rules filtered by min_confidence, and sort descending by lift.
    raise NotImplementedError("Member 2: Implement query_2_fpm(df, min_support, min_confidence).")


# Function for visualizing Query 2 association rules (e.g., Support vs Confidence colored by Lift)
# Input: rules_df (pandas DataFrame produced by query_2_fpm)
# Output: plotly.graph_objects.Figure
def plot_query_2(rules_df):
    # TODO (Member 2): Build and return an interactive Plotly figure (e.g., scatter plot of
    # support vs confidence colored by lift, with human-readable rule labels in hover tooltips).
    raise NotImplementedError("Member 2: Implement plot_query_2(rules_df).")
