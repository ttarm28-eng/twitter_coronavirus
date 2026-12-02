#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--input_path',required=True)
parser.add_argument('--key',required=True)
parser.add_argument('--percent',action='store_true')
args = parser.parse_args()

# imports
import os
import json
from collections import Counter,defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# open the input path
with open(args.input_path) as f:
    counts = json.load(f)

# normalize the counts by the total values
if args.percent:
    for k in counts[args.key]:
        counts[args.key][k] /= counts['_all'][k]

# print the count values
items = sorted(counts[args.key].items(), key=lambda item: item[1])[-10:]
for k,v in items:
    print(k,':',v)

keys = [k for k, v in items]
values = [v for k, v in items]

plt.bar(keys, values)
plt.xlabel('key')
plt.ylabel('count')
plt.tight_layout()

safe_key = args.key.replace('#', '')
output_path = f'{os.path.basename(args.input_path)}.{safe_key}.png'
plt.savefig(output_path)
