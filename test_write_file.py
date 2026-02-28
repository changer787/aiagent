from functions.write_file import write_file

test1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print(f"Result for lorem:\n{test1}")

test2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print(f"Result for morelorem file:\n{test2}")

test3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(f"Result for /tmp/temp.txt:\n{test3}")