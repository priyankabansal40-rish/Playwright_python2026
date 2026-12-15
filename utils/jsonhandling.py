import json

def jsonhandling(filepath):
  with open(filepath) as data_file:
        creds = json.load(data_file)
        return creds
   