from functions.get_file_content import get_file_content


def test_get_file_content(working_directory, file_path):
    print(f"Result for {file_path} file:")
    file_content = get_file_content(working_directory, file_path)
    print(file_content)

def test():
    test_get_file_content("calculator", "main.py")
    test_get_file_content("calculator", "pkg/calculator.py")
    test_get_file_content("calculator", "/bin/cat")
    test_get_file_content("calculator", "pkg/does_not_exist.py")

if __name__ == "__main__":
    test()