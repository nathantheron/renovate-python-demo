from app import (
    calculate_average,
    create_dataframe,
    prepare_request
)


def test_average():
    assert calculate_average([1, 2, 3]) == 2


def test_dataframe():
    df = create_dataframe()
    assert len(df) == 3


def test_request():
    request = prepare_request()
    assert request.method == "GET"