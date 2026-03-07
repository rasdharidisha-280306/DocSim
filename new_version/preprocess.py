#preparing the text given in ddocument for further calculations

def preprocesses_text(text) :
    #convert text to lowercase , remove non-letter characters , and split the words
    text = text.lower()
    cleaned_text = ""

    for c in text :
        if c.isalpha() or c.isspace() :
            cleaned_text += c
    words = cleaned_text.split()
    return words