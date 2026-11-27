import string

BASE62_CHARS= string.digits+string.ascii_letters
def id_to_base62(num: int) -> str:
    if num == 0:
        return BASE62_CHARS[0]
    result =[]
    base=len(BASE62_CHARS)

    while num>0:
        result.append(BASE62_CHARS[num%base])
        num //=base
    return ''.join(reversed(result))


