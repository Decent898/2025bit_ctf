# examine how the small getrandbits calls consume bits from 32-bit words
words = [int('11001110001111011001010001100000',2),
         int('11011000000001000101001100001011',2)]
# small outputs from earlier experiment
small = [ (4,'1100'), (8,'11011000'), (4,'1100'), (8,'01001010'), (16,'0000011110001000'), (1,'1'), (3,'001'), (11,'11110100010'), (12,'000000001001') , (32,'11101001011100110010110011111010'), (5,'10101'), (4,'1101')]

# check MSB-first consumption across words
def msb_consumption(words, pattern):
    bits = ''.join(format(w,'032b') for w in words)
    pos = 0
    out = []
    for k,_ in pattern:
        out.append(bits[pos:pos+k])
        pos += k
    return out

# check LSB-first consumption (i.e., consume bits from each word starting at LSB)
def lsb_consumption(words, pattern):
    # treat each word as 32-bit little-endian bit order
    bits = ''.join(format(w,'032b')[::-1] for w in words)  # reverse each word
    pos = 0
    out = []
    for k,_ in pattern:
        out.append(bits[pos:pos+k])
        pos += k
    return out

print('MSB-first:', msb_consumption(words, small))
print('LSB-first:', lsb_consumption(words, small))
print('expected:', [s for _,s in small])
