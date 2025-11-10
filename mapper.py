#!/usr/bin/env python3
import sys
import csv

for line in sys.stdin:
    fields = list(csv.reader([line]))[0]
    if fields[0] == "claim_id":
        continue
    claim_id, patient_id, provider_id, claim_amt, approved_amt, diag_code, status = fields
    try:
        claim_amt = float(claim_amt)
        approved_amt = float(approved_amt)
    except:
        continue

    suspicious = 0
    if approved_amt == 0 or claim_amt / max(approved_amt, 1) > 3:
        suspicious = 1
    elif status.lower() == "denied" and claim_amt > 50000:
        suspicious = 1

    print(f"{provider_id}\t{suspicious}")
