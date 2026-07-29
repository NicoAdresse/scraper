#!/bin/bash

set -e 

echo "Executing..."

echo "Running scripts..."
python main.py
echo "Done!"

echo "Moving data.csv into data/..."
mv data.csv data/
echo "Done!"

echo "Removing __pycache__/..."
rm -rf src/__pycache__
echo "Done!"

echo "Finished executing!"