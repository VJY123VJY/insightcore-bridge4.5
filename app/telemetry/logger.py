import json
import logging

logging.basicConfig(level=logging.INFO)

def log(event: dict):
    logging.info(json.dumps(event))
