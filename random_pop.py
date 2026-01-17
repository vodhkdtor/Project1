import random
def random_pop(data):
    number=random.randint(0, len(data)-1)
    return data.pop(number)
if __name__ =="__main__":
    data=[5,3,34,21,67]
    while data:
        print(random_pop(data))
