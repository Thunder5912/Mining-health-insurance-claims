# Mining Health Insurance Claims for Fraud Detection using Hadoop

## Overview
This mini project demonstrates how to detect potentially fraudulent health insurance claims using Hadoop MapReduce.
It applies basic data mining and anomaly detection logic on claim records.

## Tech Stack
- Hadoop (HDFS + MapReduce)
- Python
- Sample CSV dataset

## Dataset
Located at: `dataset/claims.csv`

| claim_id | patient_id | provider_id | claim_amount | approved_amount | diagnosis_code | claim_status |
|-----------|-------------|--------------|---------------|-----------------|----------------|---------------|
| C001      | P001        | H001         | 12000         | 12000           | D11            | Approved      |
| C002      | P002        | H001         | 90000         | 20000           | D09            | Approved      |
| C003      | P003        | H002         | 15000         | 15000           | D12            | Approved      |
| C004      | P004        | H001         | 70000         | 5000            | D09            | Denied        |

## Fraud Detection Logic
Flags a claim as potentially fraudulent if:
- Claim amount is > 3× approved amount
- A provider has multiple large denied claims

## Run on Hadoop
```bash
hdfs dfs -mkdir /fraud_detection
hdfs dfs -put dataset/claims.csv /fraud_detection/
hadoop jar /usr/lib/hadoop/hadoop-streaming.jar \
  -input /fraud_detection/claims.csv \
  -output /fraud_detection/output \
  -mapper "python3 mapper.py" \
  -reducer "python3 reducer.py" \
  -file mapper.py \
  -file reducer.py
hdfs dfs -cat /fraud_detection/output/part-00000
```

## Output Example
```
H001    3 suspicious claims
H002    0 suspicious claims
```

## License
MIT License
