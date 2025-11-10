#!/usr/bin/env python3
import sys

current_provider = None
suspicious_count = 0

for line in sys.stdin:
    provider_id, suspicious = line.strip().split("\t")
    suspicious = int(suspicious)

    if current_provider == provider_id:
        suspicious_count += suspicious
    else:
        if current_provider:
            print(f"{current_provider}\t{suspicious_count} suspicious claims")
        current_provider = provider_id
        suspicious_count = suspicious

if current_provider:
    print(f"{current_provider}\t{suspicious_count} suspicious claims")
