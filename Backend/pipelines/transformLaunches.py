# A file to read launch.csv and create launches_table.csv must match launches with satcat through launch_tag and get launch_date and decay_date from satellites
import pandas as pd
import matplotlib.pyplot as plt
import os
import pickle
DATA_LAUNCHES = 'sandbox-repo/Backend/data/unprocessed/launch.csv'
DATA_LAUNCHES_TABLE = 'sandbox-repo/Backend/data/processed/launch_table.csv'
DATA_SATELLITES_ALL = 'sandbox-repo/Backend/data/processed/all_satellites_table.csv'
# Removing unecessary data
if os.path.exists(DATA_LAUNCHES_TABLE):
    print('data launches table already exist in: ', DATA_LAUNCHES_TABLE)
else: 
    df_launches = pd.read_csv(DATA_LAUNCHES)
    df_satellites = pd.read_csv(DATA_SATELLITES_ALL)
    print(df_launches.columns)
    df_launches = df_launches.drop(columns=['#Launch_Tag', 'Launch_Date', 'Piece', 'Type', 'Name', 'PLName',
                                                'SatOwner', 'SatState', 'LV_Type', 'Flight_ID', 'Platform',
                                                'Launch_Pad', 'Ascent_Site', 'Ascent_Pad', 'Agency',
                                                'LVState', 'Launch_Code', 'LTCite'])    
    df_launches = df_launches.drop(index=0)
    print(df_launches.columns)
    print(df_satellites.columns)

    df_launches['JCAT'] = df_launches['JCAT'].astype(str).str.strip()
    df_satellites['#JCAT'] = df_satellites['#JCAT'].astype(str).str.strip()
    df_launches = df_launches.merge(
        df_satellites,
        left_on='JCAT',
        right_on='#JCAT',
        how='inner'
    )
    df_launches = df_launches.drop(columns=['#JCAT', 'Satcat', 'Launch_Tag', 'Piece', 'Type', 'Name', 'PLName',
                                        'Parent', 'SDate', 'Primary', 'DDate', 'Status', 'Dest',
                                        'Owner', 'State', 'Manufacturer', 'Bus', 'Motor', 'Mass', 'MassFlag',
                                        'DryMass', 'DryFlag', 'TotMass', 'TotFlag', 'Length', 'LFlag',
                                        'Diameter', 'DFlag', 'Span', 'SpanFlag', 'Shape', 'ODate', 'Perigee',
                                        'PF', 'Apogee', 'AF', 'Inc', 'IF', 'OpOrbit', 'OQUAL', 'AltNames'])
    df_launches["LDate"] = pd.to_datetime(df_launches["LDate"], format="%Y %b %d")
    df_launches["LDate"] = df_launches["LDate"].dt.strftime("%Y %m %d")

    df_launches_object_col = df_launches.select_dtypes(['object'])
    df_launches[df_launches_object_col.columns] = df_launches_object_col.apply(lambda x: x.str.strip())

    # df_launches = df_launches.fillna('none')
    print(df_launches.describe())
    print(df_launches.info())
    print(df_launches.head())
    # df_launches.to_csv(DATA_LAUNCHES_TABLE, index=False)
    # print("processed to launches_.csv")