def count_chars(words, chars):
    
    if not isinstance(words,list) or not isinstance(chars,str):
        return "Invalid"
    
    char_set = {c.lower() for c in chars}
    word_count = [sum(1 for c in w if c.lower() in char_set) for w in words]                
    print(word_count)
    return word_count

assert count_chars(['abba', 'babana', 'ann'], 'a') == [2, 3, 1]
assert count_chars(['Apple', 'Banana', 'cherry'], 'ae') == [2, 3, 1]
# count_chars(['abba', 'babana', 'ann'], 'a') 