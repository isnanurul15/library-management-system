class Koleksi:
    def __init__(self, id, judul):
        self.id = id
        self.judul = judul


class Buku(Koleksi):
    def __init__(self, id, judul, penulis, stok):
        super().__init__(id, judul)
        self.penulis = penulis
        self.__stok = 0
        self.stok = stok

    @property
    def stok(self):
        return self.__stok

    @stok.setter
    def stok(self, nilai):
        if nilai < 0:
            raise ValueError("Stok tidak boleh negatif")
        self.__stok = nilai

    def to_dict(self):
        return {
            "id": self.id,
            "judul": self.judul,
            "penulis": self.penulis,
            "stok": self.stok
        }