#!/bin/bash

echo "Enter username to check"
read user
while true
do
	if  who | grep -w "$user" > /dev/null
	then
		echo "User '$user' has logged in"
		break
	else 
		echo "User '$user' has not logged in, will try  again in 30 seconds"
		sleep 30
	fi
done
