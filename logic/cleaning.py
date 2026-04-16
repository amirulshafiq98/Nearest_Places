import pandas as pd


def clean_postal_code(postal):
    """
    Standardise postal codes before feeding into API calls.
    Returns a clean 6-digit string, or None if missing, or
    'Invalid Postal Code' if the format is not usable.
    """
    if postal is None or pd.isna(postal):
        return None

    code = str(postal).strip().replace(".0", "")

    if not code.isdigit():
        return "Invalid Postal Code"

    if len(code) < 6:
        return code.zfill(6)

    if len(code) > 6:
        return "Invalid Postal Code"

    return code


def build_centre_list(centre_df):
    """
    Convert Buildings sheet into a list of dictionaries.
    Raises clear errors for missing names or invalid postal codes.
    """
    centre_list = []

    for index, row in centre_df.iterrows():
        building = row["Building"]
        postal = row["Postal Code"]

        if pd.isna(building) or str(building).strip() == "":
            raise ValueError(f"'Buildings' sheet has a blank Building value at row {index + 5}.")

        clean_postal = clean_postal_code(postal)

        if clean_postal is None:
            raise ValueError(f"'Buildings' sheet has a blank Postal Code at row {index + 5}.")

        if clean_postal == "Invalid Postal Code":
            raise ValueError(f"'Buildings' sheet has an invalid Postal Code at row {index + 5}: {postal}")

        centre_list.append({
            "Building": str(building).strip(),
            "Postal Code": clean_postal
        })

    return centre_list


def build_peep_list(peep_df):
    """
    Convert Participants sheet into a list of dictionaries.
    Raises clear errors for missing names or invalid postal codes.
    """
    peep_list = []

    for index, row in peep_df.iterrows():
        name = row["Name"]
        postal = row["Postal Code"]

        if pd.isna(name) or str(name).strip() == "":
            raise ValueError(f"'Participants' sheet has a blank Name value at row {index + 5}.")

        clean_postal = clean_postal_code(postal)

        if clean_postal is None:
            raise ValueError(f"'Participants' sheet has a blank Postal Code at row {index + 5}.")

        if clean_postal == "Invalid Postal Code":
            raise ValueError(f"'Participants' sheet has an invalid Postal Code at row {index + 5}: {postal}")

        peep_list.append({
            "Name": str(name).strip(),
            "Postal Code": clean_postal
        })

    return peep_list