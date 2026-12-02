import zipfile, json, sys
import itertools
import os
from collections import Counter
from collections import defaultdict

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("filename")
parser.add_argument("--numdp", type=int)
args = parser.parse_args()

# load from file
hashtags_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'hashtags')
with open(hashtags_path) as f:
    hashtags = [line.strip() for line in f if line.strip()]
counter_lang = defaultdict(lambda: Counter())
counter_country = defaultdict(lambda: Counter())

with zipfile.ZipFile(args.filename) as z:
    for name in z.namelist():
        with z.open(name) as f:
            for i, line in itertools.islice(enumerate(f), args.numdp):
                data = json.loads(line)
                text = data['text'].lower()
                lang = data['lang']

                try:
                    country = data['place']['country_code']
                except (KeyError, TypeError):
                    country = None

                counter_lang['_all'][lang] += 1
                counter_country['_all'][country] += 1

                for hashtag in hashtags:
                    if hashtag.lower() in text:
                        counter_lang[hashtag][lang] += 1
                        counter_country[hashtag][country] += 1


# need two counters, one for languaes and one for countries
os.makedirs('outputs', exist_ok=True)
basename = os.path.basename(args.filename)
with open(f'outputs/{basename}.lang', 'w') as f:
    json.dump(counter_lang, f)
with open(f'outputs/{basename}.country', 'w') as f:
    json.dump(counter_country, f)
