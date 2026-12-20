import requests
import random

def initialisation():
    url = "https://darkermango.github.io/5-Letter-words/words.json"
    response = requests.get(url)
    data = response.json()
    words = data["words"]
    return words

def random_word_gen(list_o_words):
    answer = random.choice(list_o_words)
    return answer

def guess_check(ans, guess):
    result = ["grey"] * 5
    remaining = list(ans)

    for i in range(5):
        if guess[i] == ans[i]:
            result[i] = "green"
            remaining[i] = None

    for i in range(5):
        if result[i] != "green" and guess[i] in remaining:
            result[i] = "yellow"
            remaining[remaining.index(guess[i])] = None

    return result

def check_validity(ans, list_o_words):
    if ans in list_o_words:
        return True
    else:
        return False

def new_game(list_o_words):
    new_answer = random_word_gen(list_o_words)