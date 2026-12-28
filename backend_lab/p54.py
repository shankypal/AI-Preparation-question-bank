class Memory:
    def __init__(self):
        self.rows = {}

    def apply(self, key, revision, language, expiry):
        if language not in {"fr","en",None} or revision<1:
            raise ValueError("invalid record")
        old = self.rows.get(key)
        row = revision, language, expiry
        if old and old[0]==revision and old!=row:
            raise ValueError("conflicting revision")
        if old is None or old[0]<revision:
            self.rows[key] = row

    def read(self,key,now):
        _, lang, expires = self.rows.get(key,(0,None,0))
        return lang if now<expires else None

m = Memory()
a,b = ("north",1),("south",1)
for k in (a,b):
    m.apply(k,1,"fr",100)
m.apply(a,3,None,100)
m.apply(a,2,"en",100)
assert m.read(b,100) is None
print(m.read(a,50), m.read(b,50))
