from functions.get_file_content import get_file_content

test1 = get_file_content("calculator", "lorem.txt")
print(f"Result for lorem:\n{test1}")

test2 = get_file_content("calculator", "main.py")
print(f"Result for main file:\n{test2}")

test3 = get_file_content("calculator", "pkg/calculator.py")
print(f"Result for pkg calculator file:\n{test3}")

test4 = get_file_content("calculator", "/bin/cat")
print(f"Result for /bin/cat file\n{test4}")

test5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"Result for pkg does_not_exist file\n{test5}")