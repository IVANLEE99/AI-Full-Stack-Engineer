#file = open("第三章/test.txt", "r")
#print(file.read())
#file.close()

# file = open("第三章/test.txt", "r")

# while True:
#     result = file.read(10)
#     if not result:
#         break
#     print(result, end="")

# file.close()

# file = open("第三章/test.txt", "r")
# while True:
#     line = file.readline()
#     if not line:
#         break
#     print(line, end="")
# file.close()


# file = open("第三章/test.txt", "r")
# for line in file:
#     print(line, end="")
# file.close()

# file = open("第三章/test.txt", "r")
# content = file.readlines()
# print(content)
# file.close()


# 最佳实践
# with open("第三章/test.txt", "r") as file:
#    for line in file:
#        print(line, end="")

file = open("第三章/test2.txt", "at")
file.write("Hello World"*100 + "\n")
file.close()