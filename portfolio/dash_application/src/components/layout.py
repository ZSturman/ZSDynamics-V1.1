from dash import Dash, html
import pandas as pd

from . import type_dropdown, bar_chart

def create_layout(dash_app: Dash, data: pd.DataFrame) -> html.Div:
    return html.Div(
        className = "container",
        children=[
            html.H1(dash_app.title),
            html.Hr(),
            html.Div(
                className = "dropdown-container",
                children=[
                    type_dropdown.render(dash_app, data)
                    
                ]
            ),
            #bar_chart.render(dash_app, data)
        ]
    )