# File to get all the necessary files and place them into their own directories (choosen by the users)
import pandas as pd
# DATA_LAUNCHES_TSV = 
DATA_ORGANIZATION_TSV =  'sandbox-repo/Backend/data/unprocessed/orgs.tsv'
DATA_SITES_TSV = 'sandbox-repo/Backend/data/unprocessed/sites.tsv'
DATA_SATCAT_TSV = 'sandbox-repo/Backend/data/unprocessed/satcat.tsv'  
DATA_LAUNCHES_TSV = 'sandbox-repo/Backend/data/unprocessed/launchlog.tsv'  

DATA_DEST_ORGANIZATION =  'sandbox-repo/Backend/data/unprocessed/orgs.csv'
DATA_DEST_SITES = 'sandbox-repo/Backend/data/unprocessed/sites.csv'
DATA_DEST_SATCAT = 'sandbox-repo/Backend/data/unprocessed/satcat.csv'  
DATA_DEST_LAUNCHES = 'sandbox-repo/Backend/data/unprocessed/launch.csv'  

def tsv_to_csv(filePath, destination):
    df = pd.read_csv(filePath, sep='\t', low_memory=False)
    df.to_csv(destination, index=False)

# tsv_to_csv(DATA_ORGANIZATION_TSV, DATA_DEST_ORGANIZATION)
# tsv_to_csv(DATA_SITES_TSV, DATA_DEST_SITES)
# tsv_to_csv(DATA_SATCAT_TSV,DATA_DEST_SATCAT)
tsv_to_csv(DATA_LAUNCHES_TSV,DATA_DEST_LAUNCHES)