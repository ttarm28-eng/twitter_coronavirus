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
import matplotlib.font_manager as fm

cjk_font_names = ['Noto Sans CJK JP', 'Noto Sans CJK SC', 'WenQuanYi Zen Hei', 'Droid Sans Fallback', 'Arial Unicode MS']
available_fonts = {f.name for f in fm.fontManager.ttflist}
cjk_font = next((name for name in cjk_font_names if name in available_fonts), None)
if cjk_font:
    plt.rcParams['font.family'] = 'sans-serif'
    plt.rcParams['font.sans-serif'] = [cjk_font] + plt.rcParams['font.sans-serif']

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

basename = os.path.basename(args.input_path)
if 'country' in basename:
    category, category_plural = 'Country', 'Countries'
elif 'lang' in basename:
    category, category_plural = 'Language', 'Languages'
else:
    category, category_plural = 'Key', 'Keys'

plt.bar(keys, values)
plt.xlabel(category)
plt.ylabel('Percent of Tweets' if args.percent else 'Number of Tweets')
plt.title(f'Top {category_plural} Using {args.key}')
plt.tight_layout()

safe_key = args.key.replace('#', '')
output_path = f'{os.path.basename(args.input_path)}.{safe_key}.png'
plt.savefig(output_path)
