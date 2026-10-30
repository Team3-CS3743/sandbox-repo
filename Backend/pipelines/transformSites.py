# A file to transform sites.csv into a df that will later be the sites_table.csv
import pandas as pd
import matplotlib.pyplot as plt
import os
import pickle
DATA_SITES = 'sandbox-repo/Backend/data/unprocessed/sites.csv'
DATA_SITES_TABLE = 'sandbox-repo/Backend/data/unprocessed/launch_sites_table.csv'
# Removing unecessary data
if os.path.exists(DATA_SITES_TABLE):
    print('data sites table already exist in: ', DATA_SITES_TABLE)
else: 
    df_sites = pd.read_csv(DATA_SITES)
    print(df_sites.columns)
    df_sites = df_sites.drop(columns=['Code','Type', 'StateCode', 'TStart', 'TStop',
                                    'Error','ShortEName', 'EName', 'Group', 'UName'])
    df_sites = df_sites.rename(columns={'#Site': 'site','UCode': 'u_code','Parent': 'parent','ShortName': 'short_name','Name': 'full_name',
                                        'Location': 'location_name','Longitude': 'longitude','Latitude': 'latitude'})
    print(df_sites.columns)
    df_sites_object_col = df_sites.select_dtypes(['object'])
    df_sites[df_sites_object_col.columns] = df_sites_object_col.apply(lambda x: x.str.strip())
    print(df_sites.describe())
    print(df_sites.info())
    df_sites = df_sites.fillna('none')
    print(df_sites.info())

    df_sites.to_csv(DATA_SITES_TABLE, index=False)
    print("processed to norad_id_table.csv.")