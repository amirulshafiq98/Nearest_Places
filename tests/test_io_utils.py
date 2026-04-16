import sys
from pathlib import Path

# Add the project root folder to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd
from logic.io_utils import check_excel, column_header_check


class FakeExcelFile:
    """
    A small fake version of pd.ExcelFile for testing.
    It only includes the parts that check_excel() actually uses:
    - sheet_names
    - parse(sheet_name, header=3)
    """

    def __init__(self, sheets):
        """
        sheets is a dictionary like:
        {
            "Buildings": dataframe1,
            "Participants": dataframe2
        }
        """
        self.sheets = sheets
        self.sheet_names = list(sheets.keys())

    def parse(self, sheet_name, header=3):
        return self.sheets[sheet_name]


def test_check_excel_missing_buildings_sheet():
    """
    Test that check_excel() returns the correct error
    when the Buildings sheet is missing.
    """
    participants_df = pd.DataFrame({
        "Name": ["Ali"],
        "Postal Code": ["123456"]
    })

    fake_file = FakeExcelFile({
        "Participants": participants_df
    })

    centre_df, peep_df, status = check_excel(fake_file)

    assert centre_df is None
    assert peep_df is None
    assert status == "Uploaded file is missing required sheet(s): Buildings."


def test_check_excel_missing_participants_sheet():
    """
    Test that check_excel() returns the correct error
    when the Participants sheet is missing.
    """
    buildings_df = pd.DataFrame({
        "Building": ["HQ"],
        "Postal Code": ["654321"]
    })

    fake_file = FakeExcelFile({
        "Buildings": buildings_df
    })

    centre_df, peep_df, status = check_excel(fake_file)

    assert centre_df is None
    assert peep_df is None
    assert status == "Uploaded file is missing required sheet(s): Participants."


def test_check_excel_valid_sheets():
    """
    Test that check_excel() returns the correct DataFrames
    and status when both required sheets exist.
    """
    buildings_df = pd.DataFrame({
        "Building": ["HQ"],
        "Postal Code": ["654321"]
    })

    participants_df = pd.DataFrame({
        "Name": ["Ali"],
        "Postal Code": ["123456"]
    })

    fake_file = FakeExcelFile({
        "Buildings": buildings_df,
        "Participants": participants_df
    })

    centre_df, peep_df, status = check_excel(fake_file)

    assert status == "OK"
    assert centre_df.equals(buildings_df)
    assert peep_df.equals(participants_df)


def test_column_header_check_missing_building_column():
    """
    Test that column_header_check() catches a missing Building column.
    """
    centre_df = pd.DataFrame({
        "Postal Code": ["654321"]
    })

    peep_df = pd.DataFrame({
        "Name": ["Ali"],
        "Postal Code": ["123456"]
    })

    status = column_header_check(centre_df, peep_df)

    assert status == "'Buildings' sheet is missing required column(s): Building."


def test_column_header_check_missing_participant_postal_code():
    """
    Test that column_header_check() catches a missing Postal Code
    in the Participants sheet.
    """
    centre_df = pd.DataFrame({
        "Building": ["HQ"],
        "Postal Code": ["654321"]
    })

    peep_df = pd.DataFrame({
        "Name": ["Ali"]
    })

    status = column_header_check(centre_df, peep_df)

    assert status == "'Participants' sheet is missing required column(s): Postal Code."


def test_column_header_check_valid_columns():
    """
    Test that column_header_check() returns OK
    when all required columns are present.
    """
    centre_df = pd.DataFrame({
        "Building": ["HQ"],
        "Postal Code": ["654321"]
    })

    peep_df = pd.DataFrame({
        "Name": ["Ali"],
        "Postal Code": ["123456"]
    })

    status = column_header_check(centre_df, peep_df)

    assert status == "OK"