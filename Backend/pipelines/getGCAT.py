### Author Christian
# Description: 
# Contributors: Marcelo
import pandas as pd
df = pd.read_csv("sandbox-repo/Backend/data/unprocessed/satcat.tsv", sep='\t',low_memory=False)
df.to_csv('satcat.csv', index=False)
