import glob
import pandas as pd
import xml.etree.ElementTree as ET
from datetime import datetime

log_file = 'log_file.txt'
target_file = 'transformed_data.csv'

# --- EXTRACTION LAYER ---
# These functions handle the ingestion of raw data from different sources.


def extract_from_csv(file_to_process):
    dataframe = pd.read_csv(file_to_process)
    return dataframe


def extract_from_json(file_to_process):
    dataframe = pd.read_json(file_to_process, lines=True)
    return dataframe


def extract_from_xml(file_to_process):
    dataframe = pd.DataFrame(
        columns=['car_model', 'year_of_manufacture', 'price', 'fuel'])
    tree = ET.parse(file_to_process)
    root = tree.getroot()
    for car in root:
        car_model = car.find('car_model').text
        year_of_manufacture = car.find('year_of_manufacture').text
        price = float(car.find('price').text)
        fuel = car.find('fuel').text
        dataframe = pd.concat([dataframe, pd.DataFrame(
            [{'car_model': car_model, 'year_of_manufacture': year_of_manufacture, 'price': price, 'fuel': fuel}])], ignore_index=True)
    return dataframe


# --- EXTRACTING PROCESS ---
def extract():

    extracted_data = pd.DataFrame(
        columns=['car_model', 'year_of_manufacture', 'price', 'fuel'])

    # processing all csvfiles exclude the target_file
    for csvfile in glob.glob("*.csv"):
        if csvfile != target_file:
            extracted_data = pd.concat([extracted_data, pd.DataFrame(
                extract_from_csv(csvfile))], ignore_index=True)

    # processing all the json file
    for jsonfile in glob.glob("*.json"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(
            extract_from_json(jsonfile))], ignore_index=True)

    # processing the all xml files
    for xmlfile in glob.glob("*.xml"):
        extracted_data = pd.concat([extracted_data, pd.DataFrame(
            extract_from_xml(xmlfile))], ignore_index=True)

    return extracted_data


#  --- TRANSFORMATION LAYER ---

def transform(data):

    # transforming the price rounding the price to 2decimal point
    data['price'] = round(data.price, 2)

    return data
# --- LOADING LAYER ---


def load_data(target_file, transformed_data):
    transformed_data.to_csv(target_file)

# --- LOGGING ---


def log_process(message):
    timestamp_format = "%Y-%h-%d-%H:%M:%S"
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    with open(log_file, 'a') as file:
        file.write(timestamp + ',' + message + '\n')


# --- TESTING THE IMPLEMENTION FUNCTION ---

# Starting the ETL process
log_process("ETL Job Started")

# extraction
log_process("Extract Phase Started")
extracted_data = extract()
log_process("Extract Phase Ended")

# transformation
log_process("Transform Phase Started")
transformed_data = transform(extracted_data)

print("Transformed data")
print(transformed_data)

# loading
log_process("Loading Phase Started")
load_data(target_file, transformed_data)

log_process("Load Phase Ended")
