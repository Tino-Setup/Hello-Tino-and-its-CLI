import sys

def hello(name: str):
    print("Hello {}".format(name))

if __name__ == '__main__':
    if len(sys.argv) > 1:
        hello(sys.argv[1])
    else:
        print("Hello Tino")

