import os
import requests


try:
    API_KEY = os.environ['API_KEY_ID']
    API_KEY_SECRET = os.environ['API_KEY_SECRET']
except KeyError:
    print('API_KEY_ID and API_KEY_SECRET are required.')
    exit(1)

def main():
    print("Hello from porkpy!")


if __name__ == "__main__":
    main()
