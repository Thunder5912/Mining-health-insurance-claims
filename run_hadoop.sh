#!/bin/bash
hdfs dfs -rm -r /fraud_detection/output
hadoop jar /usr/lib/hadoop/hadoop-streaming.jar \
  -input /fraud_detection/claims.csv \
  -output /fraud_detection/output \
  -mapper "python3 mapper.py" \
  -reducer "python3 reducer.py" \
  -file mapper.py \
  -file reducer.py
hdfs dfs -cat /fraud_detection/output/part-00000
