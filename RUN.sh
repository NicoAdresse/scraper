# RUN.sh

#!/bin/bash

set -e 

echo "Executing..."

echo "Running scripts..."
python main.py
echo "Done!"


echo "Removing __pycache__/..."
rm -rf src/__pycache__
echo "Done!"

echo "Finished executing!"