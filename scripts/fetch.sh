#!/bin/sh
# Download the WRI Global Power Plant Database v1.3.0 CSV and the repository README into archive/ (frozen snapshot).
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
B=https://raw.githubusercontent.com/wri/global-power-plant-database/master
curl -sSf -A "$UA" -o global_power_plant_database.csv "$B/output_database/global_power_plant_database.csv"
curl -sSf -A "$UA" -o README.md "$B/README.md"
shasum -a 256 global_power_plant_database.csv README.md > SHA256SUMS
