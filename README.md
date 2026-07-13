#  Password Strength Checker

A Python script that checks whether a specific port on a given system is open or closed. The program should take a port number as input and return its status. This helps in understanding how systems communicate over networks.

##  Features

- Accepts an IP address or hostname as input.
- Accepts a port number (1–65535).
- Checks whether the specified TCP port is open or closed.
- Handles invalid hostnames and incorrect inputs gracefully.
- Uses a connection timeout to prevent the program from hanging.

##  Sample Output

```
========================================
         PORT STATUS CHECKER
========================================

Enter IP address or hostname: google.com
Enter port number (1-65535): 443

Checking port...

✅ Port 443 is OPEN on google.com.
```
