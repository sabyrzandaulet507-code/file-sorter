def filter_by_extension(file_list, ext):
    return [f for f in file_list if f["ext"].lower() == ext.lower()]
