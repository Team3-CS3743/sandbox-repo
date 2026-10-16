### Author: Marcelo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import pickle

# Removing unecessary data
df_satcat = pd.read_csv('../data/unprocessed/satcat.csv')
# print(df_satcat.head())
# print(df_satcat.count())
df_satcat = df_satcat.drop(columns=['Name','Parent','Primary','SDate','Status','Dest',
                                    'Manufacturer','Bus','Motor','Mass','MassFlag','DryMass','DryFlag',
                                    'TotMass','TotFlag','Length','LFlag','Diameter','DFlag','Span',
                                    'SpanFlag','Shape','ODate','Perigee','PF','Apogee','AF','Inc','IF',
                                    'OQUAL','AltNames'])

print(df_satcat.head())
df_satcat_2025_sat = df_satcat[(df_satcat['Launch_Tag'].str[:4] <= '2025') & 
                               (df_satcat['Type'].str[0] == 'P') & 
                               ((df_satcat['DDate'] == '-') | (df_satcat['DDate'].str[:4] >= '2025'))] #first conditional not needed due to ASCII value being lower than 2
print(df_satcat_2025_sat.count())
print(df_satcat_2025_sat.head(-1000))
df_satcat_2025_p = df_satcat[(df_satcat['Launch_Tag'].str[:4] <= '2025') & (df_satcat['Type'].str[0] == 'P')]

# Checking to see how many satellites match with tle data, checking both TLE 1 and TLE 2
norad_id_exist = set()
count = 0
if os.path.exists("../data/processed/norad_id_exists.txt"):
    print("File Found") 
    with open("../data/processed/norad_id_exists.txt",'rb') as file:
        print('norad_id_exists.txt found and placing in norad_id_exist variable')
        norad_id_exist = pickle.load(file)

else: 
    with open("../data/unprocessed/tle2025.txt", 'r') as file:
        for line in file:
            if(line[0] =='1'):
                count += 1
                norad_id = line[2:7].strip().zfill(5)
                norad_id_exist.add(norad_id) # norad_id
                if count % 1000000 == 0:
                    print(count , len(norad_id_exist))
    with open("../data/processed/norad_id_exists.txt", 'wb') as file_d:
        pickle.dump(norad_id_exist, file_d)
        file_d.close()
    print("processed to norad_id_exists.txt.")

for val in norad_id_exist:
    norad_ids = val.zfill(5)
print(type(norad_id_exist))
print(len(norad_id_exist))
print(list(norad_id_exist))
