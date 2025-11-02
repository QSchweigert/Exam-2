def read_words_file(filename="words.txt"):
    word_list = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                words = line.strip().split(',')
                word_list.extend([word.strip() for word in words])
    except FileNotFoundError:
        print(f"Error: File {filename} not found.")
    return word_list

def sort_words_alphabetically(word_list):
    n = len(word_list)
    for i in range(n):
        for j in range(0, n-i-1):
            if word_list[j] > word_list[j + 1]:
                word_list[j], word_list[j + 1] = word_list[j + 1], word_list[j]
    return word_list



def write_sorted_words(sorted_list, filename="sorted_words.txt"):
    try:
        with open(filename, 'w') as file:
            for word in sorted_list:
                file.write(word + '\n')
    except IOError:
        print(f'Error: Could not write to the file {filename}.')


if __name__ == '__main__':
    words_to_write = "cat, dog, animal, goat, sheep, monkey, turtle"
    with open('words.txt', 'w') as file:
        file.write(words_to_write)

    words = read_words_file()
    print(f"Original list of words: {words}")

    sorted_words = sort_words_alphabetically(words)
    print(f"Sorted list of words: {sorted_words}")

    write_sorted_words(sorted_words)
    print("Sorted words have been written to sorted_words.txt")