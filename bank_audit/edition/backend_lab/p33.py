import codecs

def decode(chunks):
    decoder = codecs.getincrementaldecoder("utf-8")()
    for block in chunks:
        if text := decoder.decode(block):
            yield text
    if tail := decoder.decode(b"", final=True):
        yield tail

print("".join(decode([b"A\xe2", b"\x82", b"\xacB"])))
