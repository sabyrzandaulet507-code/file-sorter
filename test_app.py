from files import files
from sorter import sort_by_name
from filter import filter_by_extension
from validator import clean_files

valid_files = clean_files(files + [{"name": "   ", "ext": "tmp", "size": 0}])
print("Тазартылған файлдар:", len(valid_files))
print("Атауы бойынша сұрыпталған:", [f["name"] for f in sort_by_name(valid_files)])
print("Тек PDF файлдар:", [f["name"] for f in filter_by_extension(valid_files, "pdf")])
