def lzw_encode(text):
    dictionary = {}

    for i in range(256):
        dictionary[chr(i)] = i

    next_code = 256
    current = ""
    result = []

    for char in text:
        combined = current + char

        if combined in dictionary:
            current = combined
        else:
            result.append(dictionary[current])
            dictionary[combined] = next_code
            next_code += 1
            current = char

    if current:
        result.append(dictionary[current])

    return result


def lzw_decode(compressed_codes):
    dictionary = {}

    for i in range(256):
        dictionary[i] = chr(i)

    next_code = 256

    if len(compressed_codes) == 0:
        return ""

    previous = chr(compressed_codes[0])
    result = previous

    for code in compressed_codes[1:]:
        if code in dictionary:
            entry = dictionary[code]
        elif code == next_code:
            entry = previous + previous[0]
        else:
            raise ValueError("Invalid LZW compressed data")

        result += entry

        dictionary[next_code] = previous + entry[0]
        next_code += 1

        previous = entry

    return result