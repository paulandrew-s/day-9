from typing import Sequence

def process_management(message: Sequence[str]) -> None:
    print('Message received')

    for m in message:
        print(m)

texts = [
    'Hello',
    'how are you',
    'working with fastapi'
]

process_management(texts)

text_tuple = (
    'checking the input',
    'tuple input',
    'working or not'
)

process_management(text_tuple)


