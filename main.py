import os
import csv
from itertools import chain #This will allow for the iteration through multiple files.



names_emails = {} #This is the dictionary that will store the data
files = ['messy_file1.txt', 'messy_file2.txt', 'messy_file3.txt']
for file in files:
    with open(file, 'r') as f:
        for line in f:
            no_spaces_lines = line.strip()
            parts = no_spaces_lines.split(',')

            if len(parts) != 2:
                continue
            name = parts[0].strip().title()
            email = parts[1].strip().lower().replace(" ", "")
    

      
            if name != "" and "@" in email and "." in email and email not in names_emails: #If there is an actual name and an actual email and makes sure there are no duplicate emails.
                names_emails[email] = name
            
        
        

    for email, name in names_emails.items():
        print(name,email) 

    with open("clean_customers.csv", 'w') as csv_file: #Creates a new csv file
        writer = csv.writer(csv_file)
        writer.writerow(["Name", "Email"])
        for email, name in names_emails.items():
            writer.writerow([name, email])
            
