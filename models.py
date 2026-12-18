class Hayvan:
    def __init__(
        self,
        isim,
        tur,
        cins,
        renk,
        konum,
        aciklama,
        durum,
        fotograf=""
    ):
        self.isim = isim
        self.tur = tur
        self.cins = cins
        self.renk = renk
        self.konum = konum
        self.aciklama = aciklama
        self.durum = durum
        self.fotograf = fotograf

    def sozluge_cevir(self):
        return {
            "isim": self.isim,
            "tur": self.tur,
            "cins": self.cins,
            "renk": self.renk,
            "konum": self.konum,
            "aciklama": self.aciklama,
            "durum": self.durum,
            "fotograf": self.fotograf
        }

    @staticmethod
    def sozlukten_olustur(veri):
        return Hayvan(
            isim=veri.get("isim", ""),
            tur=veri.get("tur", ""),
            cins=veri.get("cins", ""),
            renk=veri.get("renk", ""),
            konum=veri.get("konum", ""),
            aciklama=veri.get("aciklama", ""),
            durum=veri.get("durum", ""),
            fotograf=veri.get("fotograf", "")
        )


def eslestirme_puani(hayvan1, hayvan2):
    if hayvan1.durum == hayvan2.durum:
        return 0

    puan = 0

    if hayvan1.tur.lower() == hayvan2.tur.lower():
        puan += 40

    if hayvan1.cins.lower() == hayvan2.cins.lower():
        puan += 20

    if hayvan1.renk.lower() == hayvan2.renk.lower():
        puan += 25

    if hayvan1.konum.lower() == hayvan2.konum.lower():
        puan += 15

    return puan
