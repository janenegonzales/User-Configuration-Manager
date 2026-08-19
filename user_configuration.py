test_settings = {"Theme":"dark",
    "Notifications":"enabled",
    "Volume":"high"}

#st function
def add_setting(dictionary_settings, key_value):
    key = str(key_value[0]).lower()
    value = str(key_value[1]).lower()

    if key in dictionary_settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        dictionary_settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

#2nd function
def update_setting(dictionary_settings, key_value_pairs):
    key = str(key_value_pairs[0]).lower()
    value = str(key_value_pairs[1]).lower()

    if key in dictionary_settings:
        dictionary_settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

#3rd Function
def delete_setting(dictionary_settings, remove_key):
    key = remove_key.lower()

    if key in dictionary_settings:
        dictionary_settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!" 

#4th Function
def view_settings(dictionary_settings):
    
    if not dictionary_settings:
        return (f"No settings available.")
    
    new_str = ''
    for keys, values in dictionary_settings.items():
        test = (f'{keys}: {values}')
        cap_str = test.capitalize() 
        new_str += f'{cap_str}\n'

    return f"Current User Settings:\n{new_str}"

print(repr(view_settings(test_settings)))
   