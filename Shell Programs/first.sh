#!/bin/bash

dir="."          # Current directory
count=1          # Serial number initialization

echo "S.No | File Name | Creation Date"
echo "----------------------------------------"

for file in "$dir"/*      # Loop through all files in directory
do
    if [ -f "$file" ]     # Check if it is a regular file
    then
        # Get creation date (if supported), else shows last status change
        creation_date=$(stat -c %w "$file"| cut -d' ' -f1)

        # If creation date not available, use last modification date
        if [ "$creation_date" = "-" ]
        then
            creation_date=$(stat -c %y "$file"| cut -d' ' -f1 )
        fi

        echo "$count | $(basename "$file") | $creation_date"

        count=$((count+1))    # Increment serial number
    fi
done  