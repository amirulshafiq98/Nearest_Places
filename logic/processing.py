from logic.logger import setup_logger
import logging
import pandas as pd

from logic.io_utils import check_excel, column_header_check
from logic.cleaning import build_centre_list, build_peep_list
from logic.distance import top_N_splicing
from logic.output import output_dataframe


def process_workbook(input_path, output_path, top_n=3):
    setup_logger()

    logging.info("Starting pipeline")

    try:
        # Step 1: load Excel file
        xls = pd.ExcelFile(input_path)
        logging.info(f"Excel file loaded: {input_path}")

        # Step 2: validate sheet names
        centre_df, peep_df, sheet_status = check_excel(xls)
        if sheet_status != "OK":
            logging.error(f"Sheet validation failed: {sheet_status}")
            raise ValueError(sheet_status)

        logging.info("Sheet validation passed")

        # Step 3: validate column headers
        column_status = column_header_check(centre_df, peep_df)
        if column_status != "OK":
            logging.error(f"Column validation failed: {column_status}")
            raise ValueError(column_status)

        logging.info("Column validation passed")

        # Step 4: build cleaned lists
        centre_list = build_centre_list(centre_df)
        peep_list = build_peep_list(peep_df)

        logging.info(f"{len(centre_list)} centres loaded")
        logging.info(f"{len(peep_list)} participants loaded")

        # Step 5: compute distances
        final_list = top_N_splicing(top_n, centre_list, peep_list)
        logging.info("Distance calculation completed")

        # Step 6: write output file
        output_dataframe(final_list, input_path, output_path)
        logging.info(f"Output file written successfully: {output_path}")

        return output_path

    except Exception:
        logging.exception("Pipeline failed")
        raise