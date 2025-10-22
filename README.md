# ~ Welcome to my Python REPL Calculator Program! ~
#
# This calculator program includes operations for addition, subtraction, multiplication,
# division, modulus, percentage, root, power, integer division, and absolute difference.
# It incorporates multiple design patterns to ensure scalability for future updates,
# history management, logging, and testing.
#
# For the program to work properly, please ensure you have activated your
# virtual environment (venv) and installed the proper dependencies with
# "pip install -r requirements.txt". 
#
# Configure environmental variables by creating a .env file and include:
# "Log File Pathing"
# CALCULATOR_LOG_FILE=logs/calculator.log
#
# "Path to the CSV file where calculation history is saved"
# CALCULATOR_HISTORY_FILE=history/calculator_history.csv
#
# "Automatically save history after each calculation (True/False)"
# AUTO_SAVE_HISTORY=True
#
# "Maximum number of calculations to keep in memory/history"
# MAX_HISTORY_SIZE=100

# "Debug mode for more verbose logging/output (True/False)"
# DEBUG=True

# "Default character encoding"
# CALCULATOR_DEFAULT_ENCODING=utf-8

# "Calculation Settings"
# CALCULATOR_PRECISION=4
# CALCULATOR_MAX_INPUT_VALUE=999999999
#
# This program includes pytest functionality for testing purposes. Run the command "pytest" in your terminal
# to view testing coverage successes/failures and testing coverage rates for each file. GitHub Actions demonstrates
# the proper testing coverage of this program, where success is indicated as being above 90% testing coverage.
#
# To run the program, type "python3 main.py" into your terminal. To view a list of commands, type "help". To perform
# a calculation, type one of the available commands into your terminal. The REPL will prompt you for each number in your # calculation. After input, it will display the output of your calculation.
#
# Need additional help? Contact me via GitHub at https://github.com/eerath