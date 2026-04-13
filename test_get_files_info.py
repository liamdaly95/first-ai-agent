from functions.get_files_info import get_files_info


def test_get_files_info(working_directory, directory="."):
    directory_log = "current" if directory == "." else f"'{directory}'"
    print(f"Result for {directory_log} directory:")
    file_info = get_files_info(working_directory, directory)
    print(file_info)

test_get_files_info("calculator", ".")
test_get_files_info("calculator", "pkg")
test_get_files_info("calculator", "/bin")
test_get_files_info("calculator", "../")