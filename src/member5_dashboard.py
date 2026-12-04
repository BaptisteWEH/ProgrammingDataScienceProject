# Member 5 Module — Interactive Visualization Dashboard (Dash) & Static HTML Proof
# Branch: feat/member5-dashboard
# Contract: Preserve exact function signature, # Function/# Input/# Output headers,
# display all 4 Plotly figures, team member names, dataset title, and export static HTML proof.

from pathlib import Path
import plotly.graph_objects as go
# Uncomment when implementing:
# from dash import Dash, dcc, html


# Team and dataset metadata displayed prominently in the dashboard header (required by rubric)
DATASET_TITLE = "Crowdsourced Air Traffic Data from The OpenSky Network (COVID-19: April–May 2020)"
TEAM_MEMBERS = [
    "Timothée Soulez Barselo (Team Head)",
    "[TODO] Member 2",
    "[TODO] Member 3",
    "[TODO] Member 4",
    "[TODO] Member 5",
]


# Function for exporting a standalone static HTML proof of the 4-query dashboard
# Input: fig1, fig2, fig3, fig4 (plotly.graph_objects.Figure objects), output_path (str)
# Output: Path to the generated standalone HTML file
def export_dashboard_html(
    fig1,
    fig2,
    fig3,
    fig4,
    output_path="deliverables/SoulezBarselo_dashboard.html",
):
    # Ensure the output directory exists before writing the HTML proof
    target_path = Path(output_path)
    target_path.parent.mkdir(parents=True, exist_ok=True)

    # Convert each Plotly figure to an HTML div (include Plotly.js once in the first figure)
    figures = [fig1, fig2, fig3, fig4]
    figure_divs = [
        fig.to_html(full_html=False, include_plotlyjs="cdn" if idx == 0 else False)
        for idx, fig in enumerate(figures)
        if fig is not None
    ]

    # Assemble a clean standalone HTML document with dataset title and all 5 team member names
    members_html = " &bull; ".join(TEAM_MEMBERS)
    sections_html = "\n".join(
        f"<section class='card'>{div}</section>" for div in figure_divs
    )
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>OpenSky COVID-19 Air Traffic Dashboard</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 24px; background: #f8f9fa; color: #1f2937; }}
        header {{ background: #ffffff; padding: 20px; border-radius: 8px; margin-bottom: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
        .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(560px, 1fr)); gap: 20px; }}
        .card {{ background: #ffffff; padding: 16px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }}
    </style>
</head>
<body>
    <header>
        <h1>{DATASET_TITLE}</h1>
        <p><strong>ESILV — Programming for Data Science | Team:</strong> {members_html}</p>
    </header>
    <main class="grid">
        {sections_html}
    </main>
</body>
</html>
"""

    # Write the static HTML proof to disk
    target_path.write_text(html_content, encoding="utf-8")
    print(f"Static dashboard proof exported to: {target_path}")
    return target_path


# Function for building and launching the interactive Dash dashboard organizing all 4 queries
# Input: fig1, fig2, fig3, fig4 (plotly.graph_objects.Figure objects), port (int, default 8050),
#        export_html_path (str or None, default "deliverables/SoulezBarselo_dashboard.html")
# Output: None (exports static HTML proof if requested and runs the local Dash web server)
def launch_dashboard(
    fig1,
    fig2,
    fig3,
    fig4,
    port=8050,
    export_html_path="deliverables/SoulezBarselo_dashboard.html",
):
    # TODO (Member 5):
    # 1. Optionally call export_dashboard_html(fig1, fig2, fig3, fig4, export_html_path)
    #    so a static HTML proof is always generated for DVLC submission.
    # 2. Build a Dash app displaying DATASET_TITLE, all 5 TEAM_MEMBERS, and a 2x2 grid or
    #    tabbed layout containing dcc.Graph(figure=fig1..fig4).
    # 3. Run app.run(debug=False, port=port) (use jupyter_mode="external" if launched from Jupyter).
    raise NotImplementedError("Member 5: Implement launch_dashboard(fig1, fig2, fig3, fig4, port).")
