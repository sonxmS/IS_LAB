#!/bin/bash

echo "Enter the program/file name:"
read file

# Remove execute permission
chmod -x "$file"

echo "Execute permission removed for $file"
