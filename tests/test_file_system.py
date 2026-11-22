from tools.filesystem import read_file, list_files, WORKSPACE,write_file

# print("TEST 1: List files")
# print(list_files(WORKSPACE))

# print("\nTEST 2: Read valid file")
# print(read_file("README.md"))

# print("\nTEST 3: Read invalid file")
# try:
#     print(read_file("tool"))
# except ValueError as e:
#     print("Expected error:", e)

# print("\nTEST 4: Path traversal")
# try:
#     print(read_file("../../secret.txt"))
# except ValueError as e:
#     print("Expected security error:", e)

# print("\nAll tests completed!")


print(write_file("hello.txt", "Hello from my AI coding agent!"))
print(read_file("hello.txt"))
try:
    print(write_file("README.md", "Trying to overwrite README"))
except ValueError as e:
    print("Expected error:", e)
try:
    print(write_file("../../secret.txt", "This should be blocked"))
except ValueError as e:
    print("Expected security error:", e)