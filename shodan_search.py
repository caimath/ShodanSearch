from shodan import Shodan
import os
from dotenv import load_dotenv
import json

# LOAD .env
load_dotenv()
shodan_api_key = os.getenv('SHODAN_API_KEY')

# SET SHODAN API KEY
api = Shodan(shodan_api_key)

# Get IP list file
ip_list = []
with open("ip_list.txt") as f:
    ip_list_read = f.readlines()
    for ip in ip_list_read:
        ip_list.append(ip.strip())

# Search IP in the ip list
for ip in ip_list:
    hosts = api.host(ip)
    with open("info.json","a") as f:
        json.dump(hosts,f)

# Lookup an IP
for host in hosts:
    print(host)


