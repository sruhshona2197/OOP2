# 1
class Narx:
    def __init__(self, asos):
        self.asos = asos

    def jami(self):
        return self.asos

class SoliqliNarx(Narx):
    def __init__(self, asos, soliq):
        super().__init__(asos)
        self.soliq = soliq

    def jami(self):
        return super().jami() * (1 + self.soliq/100)

n = SoliqliNarx(100000, 15)
print(n.jami())



# 2
class Avtomobil:
    davlat = "O'zbekiston"

a1 = Avtomobil()
a2 = Avtomobil()
a1.davlat = 'Rossiya'
print(a1.davlat)
print(a2.davlat)


# 3
class Rang:
    asosiy = 'qizil'

r1 = Rang()
r2 = Rang()
r1.asosiy = 'ko\'k'
print(Rang.asosiy)
print(r1.asosiy)
print(r2.asosiy)



# 4
class Shakllar:
    def yuza(self, a, b):
        return a * b

    def perimetr(self, a, b):
        return 2 * (a + b)

s = Shakllar()
print(s.yuza(4, 5))
print(s.perimetr(4, 5))


# 5
class Kafe:
    nomi = 'Bahor'

print(Kafe.nomi)



# 6
class Doira:
    pass

d = Doira()
print(isinstance(d, Doira))



# 7
class Kitob:
    def __init__(self, nomi, narx=10000):
        self.nomi = nomi
        self.narx = narx

k1 = Kitob('Python')
k2 = Kitob('Java', 15000)
print(k1.narx)
print(k2.narx)
