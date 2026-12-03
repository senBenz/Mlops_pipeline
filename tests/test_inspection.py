import pandas as pd
from data_agent.services.inspection import inspect_dataset




def test_inspect_dataset():

    df = pd.DataFrame({

        "name": ["Ali", "Sara", "Ali"],

        "age": [22, 25, 22],

        "salary": [5000, None, 5000]

    })

    result = inspect_dataset(df)

    assert result["dimensions"]["rows"] == 3

    assert result["dimensions"]["columns"] == 3

    assert result["columns"]["salary"]["missing_values"] == 1

    assert result["duplicates"] == 1