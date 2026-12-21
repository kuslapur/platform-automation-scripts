import os

current_directory = os.getcwd()
print("Current Directory:", current_directory)

username = os.getlogin()
print("Username:", username)

home_directory = os.environ.get('HOME')
print("Home Directory:", home_directory)

directory = "/tmp"

if os.path.exists(directory):
    print(f"The directory '{directory}' exists.")
else:
    print(f"The directory '{directory}' does not exist.")

