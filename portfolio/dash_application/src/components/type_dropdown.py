import pandas as pd
from dash import Dash, dcc, html
from dash.dependencies import Input, Output

from ..data.loader import DataSchema
from . import ids

def render(dash_app: Dash, data: pd.DataFrame) -> html.Div:
    all_types: list[str] = data[DataSchema.ELEMENT_TYPE].tolist()
    unique_types = sorted(set(all_types), key=str)

    @dash_app.callback(
        Output(ids.TYPES_DROPDOWN, "value"),
        Input(ids.SELECT_ALL_TYPES_BUTTON, "n_clicks")
    )
    def select_all_types(_: int) -> list[str]:
        return unique_types

    return html.Div(
        children=[
            html.H6("Type"),
            dcc.Dropdown(
                id=ids.TYPES_DROPDOWN,
                options = [{"label": element_type, "value": element_type} for element_type in unique_types],
                value = unique_types,
                multi=True,
            ),
            html.Button(
                className = "dropdown-button",
                children=["Select All"],
                id=ids.SELECT_ALL_TYPES_BUTTON,
                n_clicks=0
            )
        ]
    )

