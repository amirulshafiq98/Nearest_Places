import pandas as pd
import shutil
import os


def output_dataframe(final_list, template_path, output_path):
    """
    Makes copy of uploaded/template file before adding new output sheet
    """
    # Step 1: make sure output folder exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Step 2: convert list -> DataFrame
    df_output = pd.DataFrame(final_list)

    # Step 3: copy template/input file -> output file
    shutil.copy(template_path, output_path)

    # Step 4: write into copied file
    with pd.ExcelWriter(
        output_path,
        engine="openpyxl",
        mode="a",
        if_sheet_exists="replace"
    ) as writer:
        df_output.to_excel(writer, sheet_name="Output", index=False)