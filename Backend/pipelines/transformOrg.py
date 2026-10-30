# A file to transform organization.csv into a df that will later be the organizations_table.csvimport numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import pickle
DATA_ORGS = 'sandbox-repo/Backend/data/unprocessed/orgs.csv'
DATA_ORGS_TABLE = 'sandbox-repo/Backend/data/processed/organizations_table.csv'
if os.path.exists(DATA_ORGS_TABLE):
    print('data org table already exist in: ', DATA_ORGS_TABLE)
else: 
    # Removing unecessary data
    df_orgs = pd.read_csv(DATA_ORGS)
    print(df_orgs.columns)
    df_orgs = df_orgs.drop(columns=['UCode', 'StateCode', 'Type', 'Class', 'TStart', 'TStop',
                                    'Location', 'Longitude', 'Latitude', 'Error',
                                    'Parent', 'ShortEName', 'EName', 'UName'])
    print(df_orgs.columns)
    df_orgs_object_col = df_orgs.select_dtypes(['object'])
    df_orgs[df_orgs_object_col.columns] = df_orgs_object_col.apply(lambda x: x.str.strip())
    print(df_orgs.describe())
    print(df_orgs.info())
    df_orgs['ShortName'] = df_orgs['ShortName'].fillna('none')
    df_orgs['Name'] = df_orgs['Name'].fillna('none')


    df_orgs.to_csv(DATA_ORGS_TABLE, index=False)
    print("processed to norad_id_table.csv.")