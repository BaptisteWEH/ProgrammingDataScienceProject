# Member 4 Module — External Dataset Enrichment & Query 4: Temporal Forecasting
# Branch: feat/member4-forecast
# Contract: Preserve exact function signatures, # Function/# Input/# Output headers,
# and Plotly go.Figure return type for seamless integration into SoulezBarselo_notebook.ipynb.

import os
import numpy as np
import pandas as pd
import plotly.graph_objects as go
# Uncomment when implementing:
# from statsmodels.tsa.holtwinters import ExponentialSmoothing
# from sklearn.metrics import mean_absolute_error, root_mean_squared_error


# Function for enriching flight data with an external dataset (e.g., OurAirports airports.csv)
# Input: df (pandas DataFrame), external_csv_path (str)
# Output: enriched pandas DataFrame with additional airport/country metadata
def enrich_with_external_data(df, external_csv_path):
    # TODO (Member 4): Load OurAirports airports.csv (ident, name, iso_country, municipality, type)
    # and left-join onto OpenSky 'origin' and 'destination' ICAO codes to add airport & country metadata.
    raise NotImplementedError("Member 4: Implement enrich_with_external_data(df, external_csv_path).")


# Function for Query 4: Aggregate daily flights and forecast traffic over the end of May 2020
# Input: df (pandas DataFrame), forecast_horizon (int, default 14)
# Output: pandas DataFrame containing observed, fitted, and forecasted daily flight volumes
def query_4_forecasting(df, forecast_horizon=14):
    # TODO (Member 4): Aggregate daily flight counts across the 61 days of April-May 2020,
    # split train/test (holding out the last forecast_horizon days), fit Holt-Winters or SARIMA
    # with weekly seasonality (period=7), compute MAE & RMSE, and return the forecast DataFrame.
    raise NotImplementedError("Member 4: Implement query_4_forecasting(df, forecast_horizon).")


# Function for visualizing Query 4 observed vs forecasted daily air traffic
# Input: forecast_df (pandas DataFrame produced by query_4_forecasting)
# Output: plotly.graph_objects.Figure
def plot_query_4(forecast_df):
    # TODO (Member 4): Build and return an interactive Plotly line chart comparing observed,
    # fitted, and forecasted daily flight volumes (with train/test split marker and error metrics).
    raise NotImplementedError("Member 4: Implement plot_query_4(forecast_df).")
