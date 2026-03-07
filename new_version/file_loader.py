# for reading the file or text provided by user

def file_loader(path) :
    with open(path , "r") as f :
        return f.read()
    