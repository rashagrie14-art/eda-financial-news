import pytest
import pandas as pd
import os

# This fixture loads the data once for all tests
@pytest.fixture
def data():
    # Update this path to where your dataset is stored
    path = "data/raw_analyst_ratings.csv"
    if os.path.exists(path):
        return pd.read_csv(path)
    else:
        pytest.skip("Dataset not found locally")

def test_column_existence(data):
    """Check if essential columns are present."""
    expected_columns = ['headline', 'publisher', 'date']
    for col in expected_columns:
        assert col in data.columns, f"Column {col} is missing!"

def test_headline_is_string(data):
    """Check if the headline column contains text."""
    assert data['headline'].dtype == 'object' or data['headline'].dtype == 'string'

def test_date_conversion(data):
    """Check if dates can be converted to datetime objects."""
    # We take a small sample to speed up the test
    sample_dates = pd.to_datetime(data['date'].head(10), errors='coerce')
    assert not sample_dates.isnull().all(), "Date column conversion failed!"

def test_no_empty_headlines(data):
    """Check that we don't have completely empty headlines."""
    assert data['headline'].isna().sum() < len(data), "All headlines are empty!"