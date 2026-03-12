# Shodan search

## Aim
* Shodan api = On-Demand Scanning
* Shodan internetdb API = Already done scan

## Installation

* Linux
```bash
python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
```

* Windows
```bash
```

## Requirements
* Be at list membership shodan account (100 query by month)
* Shodan API Key

## On demand scanning
* [Shodan API](https://help.shodan.io/the-basics/search-query-fundamentals)
* [Shodan API Dev Github](https://github.com/achillean/shodan-python)

## Free Access
* [Shodan internetdb](https://internetdb.shodan.io/)
* [internetdb API doc](https://internetdb.shodan.io/docs)

## To do
* [ ] Python test
* [x] Shodan tool with free Shodan internetdb API: [Shodan InternetDB API](free/shodan_free.py)

## Shodan Credits Explain
* Internet DB API: free
* 100 query credit and 100 scan credit each month
* 1 query credit = 100 results
* 1 scan credit = 1 IP -> Will use that kind of credit for this tool
