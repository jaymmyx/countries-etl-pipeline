import requests
import logging

# Set up logging to print to our console

logging.basicConfig(level=logging.INFO, format='%(levelname)s : %(message)s')

def extract_country_data() -> list:
    """
    Fetches raw JSON data from the REST Countries API.
    Returns a list of dictionaries.
    """
    url = "https://restcountries.com/v3.1/all?fields=name,region,subregion,population,area"
    logging.info(f'Initializing extraction from {url}')

    try:
        response = requests.get(url, timeout=10)
        # raise_for_status() throws an error if the API returns a 404,500,etc.
        response.raise_for_status()

        raw_data = response.json()
        logging.info(f'Successfully extracted {len(raw_data)} records')
        return raw_data
    except requests.exceptions.RequestException as e:
        logging.error(f"Extraction Failed {e}")
        # If the extractions fails, the pipeline must stop, We raise the exception
        raise

extract_country_data()