#!/usr/bin/env python3

import requests
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

base_url = "https://aap.example.com"
api_path = "/api/v2/workflow_jobs/"
params = {"unified_job_template": 732}
all_results = []
output_file = "jobs_wf732.json"

bearer_token = "redacted"  # https://aap.example.com/api/v2/tokens/

session = requests.Session()
session.headers.update(
    {"Authorization": f"Bearer {bearer_token}", "Accept": "application/json"}
)

url = f"{base_url}{api_path}"
timeout = 5  # seconds

while url:
    logger.info(f"REQ : GET {url}?{params}")
    response = session.get(url, params=params, timeout=timeout)
    response.raise_for_status()
    data = response.json()

    if "results" in data:
        logger.info(f"  Fetched {len(data['results'])} records.")
        all_results.extend(data["results"])
        logger.info(f"  Currently {len(all_results)} total records.")

    next_url = data.get("next")
    if next_url:
        logger.info(f"  Next page: {next_url}")
        url = f"{base_url}{next_url}"
        params = None  # params already in next_url
    else:
        logger.info("  No more pages.")
        url = None

with open(output_file, "x", encoding="utf-8") as fh:
    import json

    json.dump(all_results, fh, indent=2)

logger.info(f"DONE wrote to file {output_file}")

