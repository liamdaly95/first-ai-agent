from functions.run_python_file import run_python_file


def test_run_python_file(working_directory, file_path, args=None):
    print(f"Result for {file_path} file:")
    file_content = run_python_file(working_directory, file_path, args)
    print(file_content)

def test():
    test_run_python_file("calculator", "main.py")
    test_run_python_file("calculator", "main.py", ["3 + 5"])
    test_run_python_file("calculator", "tests.py")
    test_run_python_file("calculator", "../main.py")
    test_run_python_file("calculator", "nonexistent.py")
    test_run_python_file("calculator", "lorem.txt")

if __name__ == "__main__":
    test()