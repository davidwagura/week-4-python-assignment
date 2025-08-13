def modify_content(text):
    return text.upper()

try:
    filename = input("Enter the filename to read: ")
    
    with open(filename, "r") as file:
        content = file.read()
    
    modified_content = modify_content(content)
    
    new_filename = "modified_" + filename
    with open(new_filename, "w") as new_file:
        new_file.write(modified_content)
    
    print(f"Modified file saved as '{new_filename}'.")

except FileNotFoundError:
    print("❌ Error: The file does not exist.")
except PermissionError:
    print("❌ Error: You don't have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
