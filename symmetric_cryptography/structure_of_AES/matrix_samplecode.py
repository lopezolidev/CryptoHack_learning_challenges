def bytes2matrix(text):
    """ Converts a 16-byte array into a 4x4 matrix.  """
    return [list(text[i:i+4]) for i in range(0, len(text), 4)]

def matrix2bytes(matrix):
    """ Converts a 4x4 matrix into a 16-byte array.  """
    output_list = []

    # double for loop to iterate across the matrix
    for sublist in matrix:
        for b in sublist:
            output_list.append(b)

    res = ""
    # using string to append casted bytes for storing flag
    for num in output_list:
        char = chr(num)

        res += char

    print(res)


matrix = [
    [99, 114, 121, 112],
    [116, 111, 123, 105],
    [110, 109, 97, 116],
    [114, 105, 120, 125],
]

matrix2bytes(matrix)
