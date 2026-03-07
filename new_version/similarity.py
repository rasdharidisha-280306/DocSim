import math
def text_to_vector(words) :
    #make a dict to check how many timess a word has been repeated
    vect = {}
    for words in words :
        if words in vect :
            vect[words] += 1
        else :
            vect[words] = 1
    return vect


def magnitude(vect) :
    return math.sqrt(sum(count**2 for count in vect.values()))


#main output
def cosine_similarity(vect1 , vect2) :
    #find common wordss
    intersection = set(vect1.keys()) & set(vect2.keys())
    #as only common words contribute to dot product
    dot_product = sum(vect1[word]* vect2[word] for word in intersection)
    #magnitudes
    mag1 = magnitude(vect1)
    mag2 = magnitude(vect2)

    if mag1 ==0 or mag2==0 :
        return 0.0
    return dot_product / (mag1 * mag2)
