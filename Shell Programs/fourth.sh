#!/bin/bash

echo "Enter the file name:"
read file

# Generate hash and store it
sha256sum "$file" > hash.txt

echo "Original hash stored."

echo "Modify the file if you want, then press Enter to check integrity."
read

# Generate new hash
sha256sum "$file" > newhash.txt

# Compare hashes
if diff hash.txt newhash.txt > /dev/null
then
    echo "File integrity maintained. No changes detected."
else
    echo "File has been modified!"
fi
