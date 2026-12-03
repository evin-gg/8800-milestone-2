# 8800-milestone-1


## Requirements
this project has only been tested on a linux environment
sudo access is required to read and write files within the directory

Python3
sqlite3

## Installation
This project uses a Python3 virtual environment and the
setup is automated in the Makefile

to install virtual environment and requirements run:
```bash
make
```

## Usage
to run the program run:
```bash
make run
```

running the program will display all of the pcap data being actively read into the database
the program will prompt you to open the terminal if you want to test some queries
pressing enter in the terminal running the program will reset the database and close the program

Example query:
```
SELECT * FROM connections WHERE protocol==1
```
## Cleanup
to remove virtual environment run:
```bash
make clean
```

## Dataset
The provided dataset is a small capture from my home network that has been sanitized
to omit any sensitive information.