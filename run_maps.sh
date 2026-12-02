#!/bin/bash

MAX_JOBS=20

for file in /data/Twitter\ dataset/geoTwitter20-*.zip; do
    basename_file=$(basename "$file")
    if [ -f "outputs/${basename_file}.lang" ] && [ -f "outputs/${basename_file}.country" ]; then
        echo "skipping (already done): $file"
        continue
    fi

    while [ "$(jobs -rp | wc -l)" -ge "$MAX_JOBS" ]; do
        wait -n
    done
    echo "launching: $file"
    nohup python3 src/map.py "$file" > "logs/$(basename "$file").log" 2>&1 &
done

wait
echo "all map.py jobs finished"
