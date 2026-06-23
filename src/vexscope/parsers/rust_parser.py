def parse_rust_file(file_path: str):
    with open(file_path, 'r') as f:
        text = f.read()
        print(text)