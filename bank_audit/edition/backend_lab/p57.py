from unittest.mock import Mock, call

def lookup(read, key):
    try:
        return read(key)
    except TimeoutError:
        return read(key)

fake = Mock(side_effect=[TimeoutError(), "ready"])
status = lookup(fake,"A17")
assert fake.call_args_list == [call("A17"), call("A17")]
print(status, fake.call_count)
