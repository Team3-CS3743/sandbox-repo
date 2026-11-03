### Author: Marcelo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import pickle

DATA_NORAD_ID_EXIST = 'sandbox-repo/Backend/data/processed/norad_id_exists.txt'
DATA_SATELLITES_ID_TABLE ='sandbox-repo/Backend/data/processed/satellites_table.csv'
DATA_TLE_TXT = "sandbox-repo/Backend/data/unprocessed/tle2025.txt"
DATA_NORAD_ID_MATCH = "sandbox-repo/Backend/data/processed/norad_id_match_satcat.txt"
# Removing unecessary data
df_satcat = pd.read_csv('sandbox-repo/Backend/data/unprocessed/satcat.csv')
# print(df_satcat.head())
# print(df_satcat.count())

df_satcat_object_col = df_satcat.select_dtypes(['object'])
df_satcat[df_satcat_object_col.columns] = df_satcat_object_col.apply(lambda x: x.str.strip())
df_satcat = df_satcat.drop(columns=['Name','Parent','Primary','SDate','Dest',
                                    'Manufacturer','Bus','Motor','Mass','MassFlag','DryMass','DryFlag',
                                    'TotMass','TotFlag','Length','LFlag','Diameter','DFlag','Span',
                                    'SpanFlag','Shape','ODate','Perigee','PF','Apogee','AF','Inc','IF',
                                    'OQUAL','AltNames'])

# Masking to apply 2025 Operational Satelites (includes some payloads)
df_satcat_2025_operational = df_satcat[(df_satcat['Launch_Tag'].str[:4] <= '2025')
                                        & (df_satcat['Type'].str.startswith('P')) & (~df_satcat['Type'].str.startswith(('PDD', 'PDC')))
                                        & ((df_satcat['DDate'] == '-') | (df_satcat['DDate']=='') | (df_satcat['DDate'].str[:4] >='2025'))
                                        & ((df_satcat['Status'] == 'O') 
                                        | (df_satcat['Status'] == 'AO')
                                        | (df_satcat['Status'] == 'OX'))]
print(df_satcat_2025_operational.count())
# Checking to see how many satellites match with tle data, checking both TLE 1 and TLE 2

norad_id_exist = set()
count = 0
if os.path.exists(DATA_NORAD_ID_EXIST):
    print("File Found") 
    with open(DATA_NORAD_ID_EXIST,'rb') as file:
        print('norad_id_exists.txt found and placing in norad_id_exist variable')
        norad_id_exist = pickle.load(file)

else: 
    with open(DATA_TLE_TXT, 'r') as file:
        for line in file:
            if(line[0] =='1'):
                count += 1
                norad_id = line[2:7].strip().zfill(5)#zfill is not needed
                norad_id_exist.add(norad_id) # norad_id
                if count % 1000000 == 0:
                    print(count , len(norad_id_exist))
    with open(DATA_NORAD_ID_EXIST, 'wb') as file_d:
        pickle.dump(norad_id_exist, file_d)
        file_d.close()
    print("processed to norad_id_exists.txt.")
# Applying Necessary format for Noard ids, only needed if removing fill in processing
# for val in norad_id_exist:
#     norad_ids = val.zfill(5)
print(type(norad_id_exist))
print(len(norad_id_exist))

#str to int for all conversions
norad_id_nums = list(map(int,norad_id_exist))
norad_id_nums.sort()
print(norad_id_nums[0:10])

norad_id_set = set(norad_id_nums)
norad_id_set = {str(x).strip() for x in norad_id_set}
norad_id_match_satcat = df_satcat_2025_operational[df_satcat_2025_operational['Satcat'].isin(norad_id_set)] 
print(len(norad_id_match_satcat))

df_satcat_2025_operational = df_satcat_2025_operational[df_satcat_2025_operational['Satcat'].isin(norad_id_set)] 
df_satcat_2025_operational.to_csv(DATA_SATELLITES_ID_TABLE, index=False)
if os.path.exists(DATA_NORAD_ID_MATCH):
    print("File Found") 
else: 
    with open(DATA_NORAD_ID_MATCH, 'wb') as file_d:
        pickle.dump(norad_id_match_satcat, file_d)
        file_d.close()