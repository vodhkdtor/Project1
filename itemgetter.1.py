import traceback
def a():
    return 1/0
def b():
    a()
def main():
    try:
        b()
    except:
        print("Error")
        print(traceback.format_exc())

main()
