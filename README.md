## ML Enginerring Assessment
## overview
This project is python application that:
-Reads a csv file
-Loads configuration from YAML file
-Calculates the rolling mean of the 'close' column
-Generates a trading signal
-Produces metricsin JSON format
-Logs execution details

## Requirements
-Python 3.13
-pandas
-numpy
-PyYAML

## Run the Application
-python run.py --input data.csv --config config.yaml --output metrics.json --log-file run.log     
## Project Structure
msops-task/
 |--run.py
 |--config.yaml
 |--data.csv
 |--requirements.txt
 |--Dockerfile
 |--README.md

 ## Output Files
 After running the application (run.py) gernerated files are 
 -run.log
 -metrics.json

 ##
 -pothanboina shiva