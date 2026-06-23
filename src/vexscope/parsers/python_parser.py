def parse_python_file(file_path: str):
    with open(file_path, 'r') as f:
        text = f.read()
        print(text)