import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html
from dash.dependencies import Input, Output

from ..data.loader import DataSchema
from . import ids

def render(dash_app: Dash, data: pd.DataFrame) -> html.Div:
    @dash_app.callback(
        Output(ids.BAR_CHART, "children"),
        [
            Input(ids.TYPES_DROPDOWN, "value")
        ]
    )
    def update_table(element_types: list[str]) -> html.Div:
        filtered_data = data.query("Element_Type in @element_types")
        if filtered_data.shape[0] == 0:
            return html.Div("No data selected")
    


    def update_bar_chart(element_types: list[str]) -> html.Div:
        filtered_data = data.query("Element_Type in @element_types")
        if filtered_data.shape[0] == 0:
            return html.Div("No data selected")

        def create_pivot_table() -> pd.DataFrame:
            pt = filtered_data.pivot_table(
                values=DataSchema.ELEMENT,
                index=[DataSchema.ELEMENT_TYPE],
                aggfunc="sum",
                fill_value=0
            )
            return pt.reset_index().sort_values(DataSchema.ELEMENT_TYPE, ascending=False)

        fig=px.bar(
            create_pivot_table(),
            x=DataSchema.ELEMENT,
            y=DataSchema.ELEMENT_TYPE,
            color=DataSchema.ELEMENT
        )
        return html.Div(dcc.Graph(figure=fig), id=ids.BAR_CHART)

    return html.Div(id=ids.BAR_CHART)