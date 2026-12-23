def clean_files(file_list):
    return [f for f in file_list if f["name"].strip() != ""]
