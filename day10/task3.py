# Append a new line
with open("my_story.txt", "a") as file:
    file.write("\n2026-07-22")

print("New line added successfully!")

# Verify the file contents
with open("my_story.txt", "r") as file:
    content = file.read()
    print(content)
