import json
import os
import requests

# IP list
ip_list = ["8.8.8.8","1.1.1.1"]
data = {}

# Shodan InternetDB Requests
for ip in ip_list:
    r = requests.get(f'https://internetdb.shodan.io/'+ ip)
    data.update({ip:json.loads(r.content)})

# Optional save in json file
# with open('test.json', 'w') as f:
#     json.dump(data, f, indent=4) 

# Print data
for key in data:
    print(f'\n[*] Informations for',key,'[*]')
    print(f'ip: {str(data[key]["ip"])}:{str(data[key]["hostnames"]).strip()}')
    print(f'Open ports: {str(data[key]["ports"])}:vulns:{str(data[key]["vulns"])}')


