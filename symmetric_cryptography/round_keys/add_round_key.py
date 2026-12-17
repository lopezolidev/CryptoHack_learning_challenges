state = [
    [206, 243, 61, 34],
    [171, 11, 93, 31],
    [16, 200, 91, 108],
    [150, 3, 194, 51],
]

round_key = [
    [173, 129, 68, 82],
    [223, 100, 38, 109],
    [32, 189, 53, 8],
    [253, 48, 187, 78],
]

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

    return res

def add_round_key(s, k):
    """Step where each value of the state is XOR'ed with each value of the key"""
    matrix = []

    # applying sub list extraction in double loop
    for sub_s, sub_k in zip(s, k):
        sub_res = [] 
        # inside each list applying XOR operation
        for i, j in zip(sub_s, sub_k):
            
            xored = i ^ j

            sub_res.append(xored)

        matrix.append(sub_res)

    # transforming the matrix result into flag

    flag = matrix2bytes(matrix)

    return flag
    

print(add_round_key(state, round_key))

