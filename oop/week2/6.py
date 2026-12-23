def only_english(text):
    # TODO: ใช้ list comprehension แล้ว return เป็น string
    if not isinstance(text,str) :
        return "Invalid"
    result = [
        c 
        for c in text 
        if (ord("a") <= ord(c) <= ord("z")) or (ord("A") <= ord(c) <= ord("Z"))
    ]
    print(result)
    return "".join(result)

assert only_english("Hello, World!") == 'HelloWorld'