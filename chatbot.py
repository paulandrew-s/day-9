# AI chatbot receiving multiple inputs - union, sequence
from typing import Union, Sequence

InputData = Union[str, bytes]

def chatbots(inputs:Sequence[InputData]):
    for item in inputs:
        if isinstance(item, str):
            if isinstance(item, str):
                print('User text: ', item)
            else:
                print('Image uploaded: (', len(item), ' bytes)')

conversation = (
    'hi',
    'show me nearby restaurants',
    b'\x89PNG',
    'Explain this image'
)

chatbots(conversation)