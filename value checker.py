# In function anything after return doesn't run
def check(seq, elem):
    for value in seq:
        if value == elem:
            return True
    return False

def check(seq, elem): # more professional and clean
    return elem in seq
