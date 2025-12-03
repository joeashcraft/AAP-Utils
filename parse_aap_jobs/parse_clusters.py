#!/usr/bin/env python3

import sys
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

base_url = "https://aap.example.com"
base_path = "/#/jobs/workflow"


input_file = sys.argv[1]
output_file = sys.argv[2]

with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)
logger.info(f"read {len(data)} jobs from file {input_file}")

job_urls = [f"{base_url}{base_path}/{job['id']}" for job in data]
clusters = dict()

for job in data:
    _extra_vars = json.loads(job["extra_vars"])
    try:
        cluster_name = _extra_vars["openshift_cluster_name"]
    except KeyError:
        cluster_name = job["summary_fields"]["inventory"]["name"].split()[0]

    try:
        clusters[cluster_name]['job_urls'].append(f"{base_url}{base_path}/{job['id']}")
    except KeyError:
        clusters[cluster_name]={'job_urls': []}
        clusters[cluster_name]['job_urls']=[f"{base_url}{base_path}/{job['id']}"]

with open(output_file, "x", encoding="utf-8") as fh:
    json.dump(clusters, fh, indent=2)
logger.info(f"DONE wrote to file {output_file}")
