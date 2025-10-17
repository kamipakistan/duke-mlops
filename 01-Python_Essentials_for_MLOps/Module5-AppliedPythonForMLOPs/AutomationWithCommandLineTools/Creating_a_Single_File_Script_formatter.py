import json  # Import the JSON module to work with JSON data
import sys  # Import sys module to access command-line arguments
import argparse

def formatter(string, sort_keys=True, indent=4):
    """
    This function takes a JSON string and returns a formatted (pretty-printed) version of it.

    Parameters:
        string (str): The input JSON string.
        sort_keys (bool): If True, keys will be sorted alphabetically in the output.
        indent (int): Number of spaces for indentation in formatted JSON.
    """
    # Convert (parse) the incoming string into a Python dictionary or list
    loaded_json = json.loads(string)

    # Convert the Python object back to a formatted JSON string
    return json.dumps(loaded_json, sort_keys=sort_keys, indent=indent)


def main(path):
    """
    This function reads a JSON file from the given path and prints its formatted content.

    Parameters:
        path (str): The path to the JSON file to be formatted.
    """
    # Open the JSON file in read mode
    with open(path, 'r') as file:
        # Read the entire file content into a string
        loaded_file = file.read()  # Example content: {"Subjects": {"Maths": 85, "Physics": 90}}

        # Format and print the JSON content using the formatter() function
        print(formatter(loaded_file))


if __name__ == '__main__':
    """
    This ensures that the script runs only when executed directly,
    not when imported as a module in another script.
    """
    # sys.argv[-1] retrieves the last command-line argument, which is expected to be the file path
    main(sys.argv[-1])
