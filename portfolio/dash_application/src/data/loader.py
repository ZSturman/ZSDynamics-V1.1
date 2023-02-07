import pandas as pd

class DataSchema:
    ATOMIC_NUMBER = "Atomic Number"
    ELEMENT = "Element"
    SYMBOL = "Symbol"
    ATOMIC_WEIGHT = "Atomic Weight"
    ELEMENT_TYPE = "Element Type"

def load_periodic_table_data(path: str) -> pd.DataFrame:
    data = pd.read_csv(
        path,
        dtype={
            DataSchema.ATOMIC_NUMBER: int,
            DataSchema.ELEMENT: str,
            DataSchema.SYMBOL: str,
            DataSchema.ATOMIC_WEIGHT: float,
            DataSchema.ELEMENT_TYPE: str,
        },
    )
    return data