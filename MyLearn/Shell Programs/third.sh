#!/bin/bash

echo "Enter filename :"
read file

chmod -x "$file"
echo "Execution permission denied for $file"

