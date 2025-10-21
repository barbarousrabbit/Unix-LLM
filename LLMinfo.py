#!/usr/bin/env python3
"""
LLMinfo.py - A Python program to read and process large language model (LLM) information
Author: Xuyu Zhang
Student ID: 26025395
Date: October 2025
"""

# Import the system module and os module for file operations
import sys
import os

def check_file(filename):
    """
    This function is used to check the file is exist or not
    And also check the file can be read or not
    If has problem, will print error and stop program
    """
    # First check if file is exist
    if not os.path.exists(filename):
        print(f"Error: File '{filename}' does not exist")
        sys.exit(1)

    # Then check if it is a real file
    if not os.path.isfile(filename):
        print(f"Error: '{filename}' is not a file")
        sys.exit(1)

    # Finally check if we can read this file
    if not os.access(filename, os.R_OK):
        print(f"Error: File '{filename}' is not readable")
        sys.exit(1)


def read_llm_data(filename):
    """
    Read the data from file and make it to list
    Every item in list is a dictionary with model information
    """
    models = []  # Create empty list to store all models

    # First tried this way but didn't work
    # file = open(filename)
    # content = file.read()

    # Try to open file and read data
    try:
        f = open(filename, 'r')
        lines = f.readlines()  # Read all lines at once
        f.close()

        # Process each line one by one
        for line in lines:
            line = line.strip()  # Remove spaces and newline
            # print(line)  # Used for debugging
            if line != "":  # If line is not empty
                parts = line.split(',')
                # Make sure have 3 parts
                if len(parts) == 3:
                    # Create dictionary for this model
                    model_dict = {}
                    model_dict['name'] = parts[0]
                    model_dict['company'] = parts[1]
                    model_dict['specs'] = parts[2]
                    # model_dict['spec'] = parts[2]  # Wrong key name, fixed it
                    models.append(model_dict)
                # else:
                #     print("Warning: Line has wrong format")  # Debug message
    except:
        # If something wrong happened
        print("Error reading file: Cannot read the file")
        sys.exit(1)

    # print(f"Total models read: {len(models)}")  # Debug
    return models


def print_all_models(data):
    """
    This is for -a option
    Print all the model names from the data
    """
    # Check if data is empty or not
    if len(data) == 0:
        print("No models in this file")
        # return  # Not needed
    else:
        print("Models:")
        # First tried with for loop
        # for model in data:
        #     print(model['name'])

        # Use while loop instead to print each model name
        i = 0
        while i < len(data):
            model = data[i]
            print(model['name'])
            i = i + 1  # Don't forget to increment!
            # i++  # This doesn't work in Python


def print_remote_models(data):
    """
    For -r option to show remote models
    Find all models that specs is 'remote'
    """
    # Make a list to store remote model names
    remote_models = []
    # remote_model_list = []  # Better variable name?

    # Check each model one by one
    for i in range(len(data)):
        # for i in range(0, len(data)):  # Same thing
        if data[i]['specs'] == 'remote':
            # If find remote model, add to list
            remote_models.append(data[i]['name'])
            # remote_models += [data[i]['name']]  # Another way

    # Check if we found any remote models
    if len(remote_models) == 0:
        print("No remote models in this file")
    else:
        print("Remote models:")
        # Print all remote model names
        for name in remote_models:
            print(name)
        # TODO: Maybe sort them alphabetically?


def print_models_by_company(data, company):
    """
    This function for -c option
    Will find and print models belong to certain company
    """
    # Create list for storing company's models
    company_models = []

    # Look at every model
    for j in range(0, len(data)):
        current_model = data[j]
        # Check if this model belongs to the company we want
        if current_model['company'] == company:
            company_models.append(current_model['name'])

    # Print the results
    if company_models == []:  # No models found
        print(f"No models from {company} in this file")
    else:
        print(f"Models from {company}:")
        # Print each model from this company
        k = 0
        while k < len(company_models):
            print(company_models[k])
            k += 1


def print_models_by_size(data, size_str):
    """
    Function for -s option
    Find models that parameter size is smaller or equal to given size
    Remote models will not be checked
    """
    # First convert string to number
    size_limit = 0
    try:
        size_limit = float(size_str)
        # size_limit = int(size_str)  # First tried int but need float
    except:
        print("Error: Invalid size parameter")
        sys.exit(1)

    matching_models = []  # Store models that match
    # found = False  # Not used anymore

    # Check every model
    index = 0
    while index < len(data):
        model = data[index]
        # Skip if it is remote model
        if model['specs'] != 'remote':
            # if model['specs'] == 'remote':  # Wrong condition, fixed
            #     continue
            # Try to convert specs to number
            try:
                model_size = float(model['specs'])
                # Check if size is ok
                if model_size <= size_limit:
                    matching_models = matching_models + [model['name']]
                    # found = True
                # elif model_size < size_limit:  # Wrong, should be <=
                #     matching_models.append(model['name'])
            except:
                # Cannot convert to number, just skip
                pass
        index = index + 1

    # Print result based on what we found
    if len(matching_models) == 0:
        print(f"No models with up to {size_str}B parameters in this file")
    else:
        print(f"Models with up to {size_str}B parameters:")
        # Use simple loop to print
        for m in matching_models:
            print(m)


def print_version_info():
    """
    Show version information when use -v
    Print my name and student number
    """
    # Print all the information
    print("LLMinfo.py - Version 1.0")
    print("Author: Xuyu Zhang")
    print("Student ID: 26025395")
    print("Date of completion: October 2025")
    print("UNIX Systems Programming Assignment")


def print_usage_error():
    """
    When user input wrong command, show this error message
    Tell user how to use this program correctly
    """
    # Print error message first
    print("Error: Invalid command syntax")
    # Then show correct usage
    print("Usage: python LLMinfo.py option argument_file")
    print("Options:")
    print("  -a                    : List all models")
    print("  -r                    : List remote models")
    print("  -c company            : List models from company")
    print("  -s size               : List models with up to size B parameters")
    print("  -v                    : Show version information")
    # Exit program with error code
    sys.exit(1)


def main():
    """
    The main function that control everything
    It will check command line arguments and decide what to do
    """
    # Debug: print arguments
    # print("Arguments:", sys.argv)
    # print("Number of arguments:", len(sys.argv))

    # First check if we have enough arguments
    args_count = len(sys.argv)
    # argc = len(sys.argv)  # Changed variable name

    if args_count < 3:
        # Too few arguments
        print_usage_error()
        # sys.exit(1)  # Already exit in print_usage_error()

    # Handle 3 arguments case (for -a, -r, -v)
    if args_count == 3:
        option = sys.argv[1]
        file_name = sys.argv[2]
        # filename = sys.argv[2]  # Different variable name

        # Must check file is ok first
        check_file(file_name)

        # Check which option user want
        if option == '-a' or option == '--all':  # Also tried --all
            # Show all models
            llm_data = read_llm_data(file_name)
            print_all_models(llm_data)
            # return  # No need to return here
        elif option == '-r':
            # Show remote models only
            llm_data = read_llm_data(file_name)
            print_remote_models(llm_data)
        elif option == '-v':
            # Show version info, still need valid file
            print_version_info()
            # No need to read file for -v option
        elif option == '-c':
            # This need company name but not provided
            # print("Error: Missing company name")
            print_usage_error()
        elif option == '-s':
            # This need size but not provided
            # print("Error: Missing size parameter")
            print_usage_error()
        else:
            # Don't know this option
            # print(f"Unknown option: {option}")  # Debug
            print_usage_error()

    # Handle 4 arguments case (for -c and -s)
    elif args_count == 4:
        opt = sys.argv[1]
        parameter = sys.argv[2]
        file_path = sys.argv[3]

        # Check file exists and readable
        check_file(file_path)

        if opt == '-c':
            # Filter by company name
            models_data = read_llm_data(file_path)
            print_models_by_company(models_data, parameter)
        elif opt == '-s':
            # Filter by size
            models_data = read_llm_data(file_path)
            print_models_by_size(models_data, parameter)
        else:
            # This option doesn't exist or wrong format
            print_usage_error()

    else:
        # Too many arguments, not correct
        print_usage_error()


# Start of the program
if __name__ == "__main__":
    main()