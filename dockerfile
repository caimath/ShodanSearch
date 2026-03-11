FROM python:3.12-slim

COPY .env requirements.txt shodan_search.py json_module.py ip_list.txt /app/
WORKDIR /app
RUN pip install --upgrade pip
RUN pip install -r requirements.txt

CMD ["bash"]