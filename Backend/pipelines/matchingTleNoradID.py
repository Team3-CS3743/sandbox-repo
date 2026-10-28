import pandas as pd
import os 
import pickle
norad_id_table_list=[]
norad_id = None
TLE1 = None
TLE2 = None
timeStamp = None
currID = None
count=0
df = pd.DataFrame(columns=["norad_id", "time_stamp", "TLE1", "TLE2"])
if os.path.exists("sandbox-repo/Backend/data/processed/norad_id_table.csv"):
    print("File norad table found")
    df = pd.read_csv('sandbox-repo/Backend/data/processed/norad_id_table.csv')
else: 
    if not os.path.exists("sandbox-repo/Backend/data/processed/norad_id_exists.txt"):
        raise FileNotFoundError('File norad_id_exists.txt is missing')
    print('Loading norad_id_exists.txt')
    with open("sandbox-repo/Backend/data/processed/norad_id_exists.txt",'rb') as file:
        data = pickle.load(file)
    print('norad_id_match_satcat.txt found and placed in norad_id_match_satcat variable')
    norad_id_match_satcat={str(x).strip() for x in data}

    print('Parsing through tle2025 file and matching norad ids')
    with open("sandbox-repo/Backend/data/unprocessed/tle2025.txt", 'r') as file:
        for line in file:
            count += 1
            line = line.strip()
            if not line:
              continue  # Skip blank lines safely
            norad_id = line[2:7].strip()#zfill is not needed
            if(norad_id in norad_id_match_satcat):
                if(line[0] == '1'):
                    TLE1 = line
                    timeStamp = line[18:32].strip()
                    currID = norad_id
                elif((line[0] == '2' and TLE1) and (currID==norad_id)):
                    TLE2 = line
                    norad_id_table_list.append({
                        "norad_id": norad_id,
                        "time_Stamp":timeStamp,
                        "TLE1":TLE1,
                        "TLE2":TLE2
                    })
                    norad_id,timeStamp,TLE1,TLE2,currID=None, None, None,None,None
            if count % 1000000 == 0:
                print(count)
    df = pd.DataFrame(norad_id_table_list)
    df.to_csv('sandbox-repo/Backend/data/processed/norad_id_table.csv', index=False)
    print("processed to norad_id_table.csv.")

