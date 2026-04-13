import pandas as pd
import logging

def transform_country_data(raw_data: list) -> pd.DataFrame:
    """
    Flattens and cleans the raw json data into a Pandas dataframe
    """
    logging.info("Starting Data transformation ...")
    # 1. Flatten the nested JSON 
    # pd.json_normalize takes nested dictionaries and flattens them into columns
    # 'name': {'common': 'Kenya'} becomes a column named 'name.common'
    df = pd.json_normalize(raw_data)

    # 2. Select the columns we only need for our database
    columns_to_keep = [
        'name.common',
        'region',
        'subregion',
        'population',
        'area'
    ]

    # Filter the dataframe
    # We use a list comprehension to check if the column exists in the data first
    # to prevent errors if the API changes in structure
    actual_columns = [col for col in columns_to_keep if col in df.columns]
    df = df[actual_columns]

    # 3. Rename columns for PostgreSQL compatibility (snake_case no dots)
    df.rename(
        columns= {
            'name.common': 'country_name'
        }, inplace=True
    )

    # 4.Handling missing data 
    # Some countries may not have a subregion or area defined
    # We fill missing text with Unknowns and missing numbers with 0
    df['subregion'] = df['subregion'].fillna('Unknown')
    df['area'] = df['area'].fillna('0.0')

    logging.info(f'Transformation complete. Dataframe shape {df.shape}')
    return df
