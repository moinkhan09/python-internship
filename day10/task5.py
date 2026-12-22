# Read the text file
with open("my_story.txt", "r") as file:
    content = file.read()

# Count total words
words = content.split()
total_words = len(words)

print("Total number of words:", total_words)




