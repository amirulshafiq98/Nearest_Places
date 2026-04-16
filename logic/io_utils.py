def check_excel(file):
    """
    Check whether the uploaded workbook contains the required sheets.
    Returns:
        centre_df, peep_df, status_message
    """
    required_sheets = ["Buildings", "Participants"]
    missing_sheets = [sheet for sheet in required_sheets if sheet not in file.sheet_names]

    if missing_sheets:
        missing_text = ", ".join(missing_sheets)
        return None, None, f"Uploaded file is missing required sheet(s): {missing_text}."

    centre_df = file.parse("Buildings", header=3)
    peep_df = file.parse("Participants", header=3)

    return centre_df, peep_df, "OK"


def column_header_check(centre, peeps):
    """
    Check whether the required columns exist in each sheet.
    Returns a human-friendly status message.
    """
    centre_required = ["Building", "Postal Code"]
    peep_required = ["Name", "Postal Code"]

    missing_centre = [col for col in centre_required if col not in centre.columns]
    if missing_centre:
        missing_text = ", ".join(missing_centre)
        return f"'Buildings' sheet is missing required column(s): {missing_text}."

    missing_peep = [col for col in peep_required if col not in peeps.columns]
    if missing_peep:
        missing_text = ", ".join(missing_peep)
        return f"'Participants' sheet is missing required column(s): {missing_text}."

    return "OK"