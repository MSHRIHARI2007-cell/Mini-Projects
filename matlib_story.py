#read the txt file to find the words
with open("story.txt", "r") as file:
    story = file.read()

words = set()
start_of_word = -1

target_start = "<"
target_end = ">"


for i ,charecter in enumerate(story):
    if charecter == target_start:
        start_of_word = i

    if charecter == target_end and start_of_word != -1:
        word = story[start_of_word: i + 1]
        words.add(word)
        start_of_word = -1

answers = {}
for word in words:
    answer = input(f"Enter a word for {word}: ")
    answers[word] = answer

for word in words:
    story = story.replace(word,answers[word])

print(story)
