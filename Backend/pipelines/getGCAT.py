### Author Christian
# Description: 
# Contributors: Marcelo
import csv
import re

with open("../data/unprocessed/satcat.tsv") as fd, open('../data/unprocessed/satcat.csv','w', newline='') as newfile:
    rd = csv.reader(fd, delimiter="\t", quotechar='"')
    for row in rd:
        for i in range(len(row)):
            row[i] = re.sub(r" {2,}", "", row[i])
            row[i] = row[i].strip()
        csv_line = csv.writer(newfile)
        csv_line.writerow(row)
fd.close()
newfile.close()
