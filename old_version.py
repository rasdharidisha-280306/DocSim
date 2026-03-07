import math
# read two documents
file1 = r"D:\ABtalks\1.txt"
file2 = r"D:\ABtalks\2.txt"
#to read the content of the documents
with open(file1, 'r') as f1:
    content1 = f1.read()
with open(file2, 'r') as f2:
    content2 = f2.read()

print("Document 1:", content1)
print("Document 2:", content2)
#to convert the text into ascii values
vect1 = [ord(c) for c in content1]
vect2 = [ord(c) for c in content2]

print("ASCII values of doc1:", vect1)
print("ASCII values of doc2:", vect2)

length = min(len(vect1), len(vect2))
vect1 = vect1[:length]
vect2 = vect2[:length]

print(f"\n \n \n \n \n this is the polished list of ascii values for \n of vector1 {vect1} \n and \n vector2 = {vect2}")
dot_product = sum(a*b for a,b in zip(vect1, vect2))

print("Dot Product =", dot_product)

#for cosine similarity = dot produc / sum of  magnitudes of the vectors
magnitude1 = math.sqrt(sum(a*a for a in vect1))
magnitude2 = math.sqrt(sum(b*b for b in vect2))

cosine_similarity = (dot_product) / (magnitude1 * magnitude2)
print(f"cosine similarity for the given two documents is : {cosine_similarity}")
