import os
import csv

def file_checker(filename:str, fields:list):
    if os.path.exists(filename):
        pass
    else:
        with open(filename, "w", newline="") as file:
            writer=csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()