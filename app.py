import pandas as pd
import numpy as np
import requests


def calculate_average(numbers):
    return np.mean(numbers)


def create_dataframe():
    df = pd.DataFrame({"value": [1, 2]})

    df = df.append(
        {"value": 3},
        ignore_index=True
    )

    return df


def prepare_request():
    return requests.Request(
        "GET",
        "https://example.com"
    ).prepare()