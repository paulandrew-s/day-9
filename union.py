from typing import Union

def process_input(data: Union[str, bytes]) -> None:
    if isinstance(data, str):
        print('Processing text: ', data)
    elif isinstance(data, bytes):
        print('Processing image/audio bytes: ', data)


process_input('Artificial Intelligence')
process_input(b'\x89PNG')

# 89 - Non-printable byte used to identify PNG image
# PNG - PNG image
# \r - Carriage return
# \n - New line
