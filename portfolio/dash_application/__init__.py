import dash
from dash import html, dcc
from dash_bootstrap_components.themes import BOOTSTRAP
from .src.components.layout import create_layout
from .src.data.loader import load_periodic_table_data

back_button = html.A(html.Button("Back"), href="javascript:history.back()")

DATA_PATH = "portfolio/dash_application/data/periodic_table.csv"

def create_dash_application(flask_app):
    data = load_periodic_table_data(DATA_PATH)
    dash_app = dash.Dash(server=flask_app, name="Dashboard", url_base_pathname="/dash_app/", external_stylesheets=[BOOTSTRAP])
    dash_app.title = "Periodic Table Dashboard"
    dash_app.layout = create_layout(dash_app, data)

    return dash_app



