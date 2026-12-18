import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
import shutil

from .models import Hayvan, eslestirme_puani
from .storage import hayvanlari_kaydet, hayvanlari_yukle


PROJE_KLASORU = Path(__file__).resolve().parent.parent
RESIM_KLASORU = PROJE_KLASORU / "images"


class PatiBulUygulamasi:

    def __init__(self):
        self.pencere = tk.Tk()
        self.pencere.title("PatiBul - Kayıp Hayvan Bulma Platformu")
        self.pencere.geometry("850x600")
        self.pencere.configure(bg="#F5F0E8")

        self.hayvanlar = hayvanlari_yukle()

        self.ana_ekran()

    def ana_ekran(self):
        baslik = tk.Label(
            self.pencere,
            text="PATİBUL",
            font=("Arial", 28, "bold"),
            bg="#F5F0E8",
            fg="#684B35"
        )
        baslik.pack(pady=20)

        aciklama = tk.Label(
            self.pencere,
            text="Kayıp dostlarımızı yeniden buluşturuyoruz.",
            font=("Arial", 13),
            bg="#F5F0E8"
        )
        aciklama.pack(pady=5)

        tk.Button(
            self.pencere,
            text="Kayıp Hayvan Bildir",
            command=lambda: self.kayit_formu("Kayıp"),
            width=25,
            height=2,
            bg="#B97A57",
            fg="white",
            font=("Arial", 12, "bold")
        ).pack(pady=15)

        tk.Button(
            self.pencere,
            text="Bulunan Hayvan Bildir",
            command=lambda: self.kayit_formu("Bulundu"),
            width=25,
            height=2,
            bg="#77966D",
            fg="white",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        tk.Button(
            self.pencere,
            text="Hayvanları Görüntüle",
            command=self.hayvanlari_goster,
            width=25,
            height=2,
            bg="#647D91",
            fg="white",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

        tk.Button(
            self.pencere,
            text="Otomatik Eşleştirme",
            command=self.eslestirmeleri_goster,
            width=25,
            height=2,
            bg="#8B719D",
            fg="white",
            font=("Arial", 12, "bold")
        ).pack(pady=10)

    def kayit_formu(self, durum):
        form = tk.Toplevel(self.pencere)
        form.title(durum + " Hayvan Bildir")
        form.geometry("450x600")
        form.configure(bg="#F5F0E8")

        tk.Label(
            form,
            text=durum.upper() + " HAYVAN BİLDİR",
            font=("Arial", 18, "bold"),
            bg="#F5F0E8",
            fg="#684B35"
        ).pack(pady=15)

        alanlar = {}

        alan_isimleri = [
            ("Hayvanın adı", "isim"),
            ("Türü (Kedi, Köpek vb.)", "tur"),
            ("Cinsi", "cins"),
            ("Rengi", "renk"),
            ("Konumu", "konum"),
            ("Açıklama", "aciklama")
        ]

        for etiket, anahtar in alan_isimleri:
            tk.Label(
                form,
                text=etiket,
                bg="#F5F0E8",
                font=("Arial", 10)
            ).pack()

            giris = tk.Entry(form, width=40)
            giris.pack(pady=5)

            alanlar[anahtar] = giris

        fotograf_yolu = {"deger": ""}

        fotograf_etiketi = tk.Label(
            form,
            text="Henüz fotoğraf seçilmedi.",
            bg="#F5F0E8"
        )
        fotograf_etiketi.pack(pady=8)

        def fotograf_sec():
            secilen = filedialog.askopenfilename(
                title="Hayvan fotoğrafı seç",
                filetypes=[
                    ("Resim dosyaları", "*.png *.jpg *.jpeg *.gif")
                ]
            )

            if secilen:
                fotograf_yolu["deger"] = secilen
                fotograf_etiketi.config(
                    text=Path(secilen).name
                )

        tk.Button(
            form,
            text="Fotoğraf Seç",
            command=fotograf_sec
        ).pack(pady=5)

        def kaydet():
            bilgiler = {
                anahtar: giris.get().strip()
                for anahtar, giris in alanlar.items()
            }

            if not bilgiler["tur"] or not bilgiler["renk"] or not bilgiler["konum"]:
                messagebox.showwarning(
                    "Eksik Bilgi",
                    "Tür, renk ve konum alanlarını doldurmalısın.",
                    parent=form
                )
                return

            RESIM_KLASORU.mkdir(parents=True, exist_ok=True)

            yeni_fotograf = ""

            if fotograf_yolu["deger"]:
                kaynak = Path(fotograf_yolu["deger"])
                hedef = RESIM_KLASORU / kaynak.name

                if kaynak.resolve() != hedef.resolve():
                    shutil.copy2(kaynak, hedef)

                yeni_fotograf = str(hedef.relative_to(PROJE_KLASORU))

            yeni_hayvan = Hayvan(
                isim=bilgiler["isim"],
                tur=bilgiler["tur"],
                cins=bilgiler["cins"],
                renk=bilgiler["renk"],
                konum=bilgiler["konum"],
                aciklama=bilgiler["aciklama"],
                durum=durum,
                fotograf=yeni_fotograf
            )

            self.hayvanlar.append(yeni_hayvan)
            hayvanlari_kaydet(self.hayvanlar)

            messagebox.showinfo(
                "Başarılı",
                "Hayvan kaydı başarıyla oluşturuldu.",
                parent=form
            )

            form.destroy()

        tk.Button(
            form,
            text="Kaydı Tamamla",
            command=kaydet,
            bg="#77966D",
            fg="white",
            font=("Arial", 11, "bold")
        ).pack(pady=20)

    def hayvanlari_goster(self):
        pencere = tk.Toplevel(self.pencere)
        pencere.title("Hayvan Kayıtları")
        pencere.geometry("750x450")

        tablo = ttk.Treeview(
            pencere,
            columns=("isim", "tur", "renk", "konum", "durum"),
            show="headings"
        )

        basliklar = {
            "isim": "Ad",
            "tur": "Tür",
            "renk": "Renk",
            "konum": "Konum",
            "durum": "Durum"
        }

        for anahtar, baslik in basliklar.items():
            tablo.heading(anahtar, text=baslik)
            tablo.column(anahtar, width=130)

        for hayvan in self.hayvanlar:
            tablo.insert(
                "",
                "end",
                values=(
                    hayvan.isim,
                    hayvan.tur,
                    hayvan.renk,
                    hayvan.konum,
                    hayvan.durum
                )
            )

        tablo.pack(fill="both", expand=True, padx=10, pady=10)

    def eslestirmeleri_goster(self):
        pencere = tk.Toplevel(self.pencere)
        pencere.title("Otomatik Hayvan Eşleştirme")
        pencere.geometry("700x450")

        metin = tk.Text(pencere, font=("Arial", 11))
        metin.pack(fill="both", expand=True, padx=10, pady=10)

        eslesme_bulundu = False

        for i in range(len(self.hayvanlar)):
            for j in range(i + 1, len(self.hayvanlar)):
                birinci = self.hayvanlar[i]
                ikinci = self.hayvanlar[j]

                puan = eslestirme_puani(birinci, ikinci)

                if puan >= 60:
                    eslesme_bulundu = True

                    metin.insert(
                        "end",
                        f"Eşleşme bulundu! ({puan} puan)\n"
                        f"İlk kayıt: {birinci.tur} - {birinci.renk} - {birinci.konum}\n"
                        f"İkinci kayıt: {ikinci.tur} - {ikinci.renk} - {ikinci.konum}\n"
                        "------------------------------\n"
                    )

        if not eslesme_bulundu:
            metin.insert(
                "end",
                "Şu anda uygun bir eşleşme bulunamadı."
            )

        metin.config(state="disabled")

    def calistir(self):
        self.pencere.mainloop()


def ana_ekrani_goster():
    uygulama = PatiBulUygulamasi()
    uygulama.calistir()
