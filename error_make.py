class MyError(Exception):
    def __str__(self):
        return "허용되지 않는 별명"

def say_nick(nick):
    if nick =='idiot':
        raise MyError()
    print(nick)
try:
    say_nick("angel")
    say_nick("idiot")
except MyError as e:
    print(e)
