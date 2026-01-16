# ETL Process for Car Data

This project implements an Extract, Transform, Load (ETL) pipeline to process car data from various formats (CSV, JSON, XML) and consolidate it into a single, transformed CSV file.

## Project Structure

The main script `etl_code.py` (or the provided Colab notebook cells) contains the following layers:

1.  **Extraction Layer**: Functions to read data from different source file formats.
    *   `extract_from_csv(file_to_process)`: Extracts data from a CSV file.
    *   `extract_from_json(file_to_process)`: Extracts data from a JSON file (line-delimited).
    *   `extract_from_xml(file_to_process)`: Extracts data from an XML file.
    *   `extract()`: Orchestrates the extraction by iterating through all `.csv`, `.json`, and `.xml` files in the current directory and consolidating the data into a single Pandas DataFrame.

2.  **Transformation Layer**: Function to apply transformations to the extracted data.
    *   `transform(data)`: Rounds the `price` column to two decimal places.

3.  **Loading Layer**: Function to load the transformed data into a target file.
    *   `load_data(target_file, transformed_data)`: Saves the DataFrame to a CSV file.

4.  **Logging**: `log_process(message)` function to record the status and timestamps of the ETL process steps into a `log_file.txt`.

## Files

*   `log_file.txt`: Records the execution log of the ETL process.
*   `transformed_data.csv`: The output file containing the consolidated and transformed car data.
*   Input files (e.g., `cars.csv`, `data.json`, `vehicles.xml`) are expected to be in the same directory as the script. (These are not provided in the current environment but would be required for a full run).

## How to Run

1.  **Ensure Input Files**: Place your CSV, JSON, and XML car data files in the same directory as this script.
2.  **Execute the Script**: Run the code cells in the notebook sequentially.
    *   The `ETL Job Started` message will be logged.
    *   Data will be extracted from all recognized input files.
    *   Extracted data will be transformed (prices rounded).
    *   Transformed data will be loaded into `transformed_data.csv`.
    *   The `ETL Job Ended` message will be logged.

## Output

Upon successful execution, two main output files will be generated:

*   `transformed_data.csv`: Contains the aggregated and cleaned car data.

*   `log_file.txt`: Provides a timestamped record of the ETL process execution.


## To Run The Script
* unzip the datasource.zip

* used this script in you terminal
* unzip datasource.zip
