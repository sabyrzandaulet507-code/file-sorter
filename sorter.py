def sort_by_name(file_list):
    return sorted(file_list, key=lambda f: f["name"].lower())
