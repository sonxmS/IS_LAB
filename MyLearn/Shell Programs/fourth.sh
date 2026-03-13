#!/bin/bash

echo "Enter the file name:"
read file

sha256sum "$file" > hash.txt
echo "File hash stored"

echo "Modify the file if you want, then press Enter"
read

sha256sum "$file" > newhash.txt

if diff hash.txt newhash.txt > /dev/null
then
	echo "No Modification"
else 
	echo "Modification"
fi
