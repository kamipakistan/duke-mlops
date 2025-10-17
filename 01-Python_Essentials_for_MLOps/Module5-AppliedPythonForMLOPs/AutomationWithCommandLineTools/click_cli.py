import json  # Import the JSON module to work with JSON data
import click

def formatter(string, sort_keys=False, indent=4):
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

@click.command("main")
@click.version_option('0.0.3', prog_name='hello')
@click.argument('path', type=click.Path(exists=True))
@click.option('--sort', '-s', is_flag=True)
def main(path, sort):

    # Open the JSON file in read mode
    with open(path, 'r') as file:
        # Read the entire file content into a string
        loaded_file = file.read()  # Example content: {"Subjects": {"Maths": 85, "Physics": 90}}

        # Format and print the JSON content using the formatter() function
        print(formatter(loaded_file, sort_keys=sort))


if __name__ == '__main__':
    main()
