def average_word_length(input):
    lista = [c for c in input if c != " "]
    return len(lista) / len(input.split(' '))


print(average_word_length('hej hej hej hejs'))
