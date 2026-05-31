import pgzrun
from pgzero.actor import Actor

# Editörün (linter) hata vermesini engellemek için screen nesnesini global olarak bildiriyoruz
screen = None  # type: ignore


# Pencere Boyutları
WIDTH = 600
HEIGHT = 600
TITLE = "Gelişmiş Clicker Oyunu"

# Kostüm Listesi (images klasöründeki dosya adları, uzantısız)
KOSTUMLER = [
    "iron",  # 0 - 4 tık arası
    "gold",  # 5 - 9 tık arası
    "diamond",  # 10 - 14 tık arası
    "netherite",  # 15 - 19 tık arası
    "emrald",  # 20 - 24 tık arası
    "emrald"   # 25 ve üzeri tık
]

# Oyun Değişkenleri
skor = 0
mevcut_kostum_indeksi = 0

# Tıklanabilir Karakter (Actor) Oluşturma
# İlk başta listenin 0. elemanı olan "kostum0" ile başlar
karakter = Actor(KOSTUMLER[mevcut_kostum_indeksi])
karakter.pos = (WIDTH // 2, HEIGHT // 2) # Ekranın tam ortasına yerleştir

def draw():
    # Ekranı temizle (Arka plan rengi: Koyu Gri)
    screen.fill((40, 40, 40))
    
    # Karakteri ekrana çiz
    karakter.draw()
    
    # Skor ve Kostüm Durumu Bilgilerini Yazdır
    screen.draw.text(f"Skor: {skor}", (20, 20), fontsize=40, color="white")
    
    if skor >= 25:
        screen.draw.text("Maksimum Seviye!", (20, 70), fontsize=30, color="gold")
    else:
        screen.draw.text(f"Sonraki Evrim: {5 - (skor % 5)} tık kaldı", (20, 70), fontsize=25, color="lightgray")

def on_mouse_down(pos):
    global skor, mevcut_kostum_indeksi
    
    # Eğer farenin tıklandığı pozisyon karakterin üzerindeyse
    if karakter.collidepoint(pos):
        skor += 1
        
        # Kostüm değiştirme mantığı (Maksimum 25 tık ve 5. indeks)
        if skor <= 25:
            # Her 5 tıklamada bir indeks bir artar (Örn: 5/5=1, 10/5=2...)
            yeni_indeks = skor // 5
            
            # Eğer indeks değiştiyse karakterin görselini güncelle
            if yeni_indeks != mevcut_kostum_indeksi:
                mevcut_kostum_indeksi = yeni_indeks
                karakter.image = KOSTUMLER[mevcut_kostum_indeksi]
                
                # Küçük bir görsel geri bildirim: Kostüm değişince karakter hafifçe büyüsün/kıpırdasın istersen
                print(f"Kostüm değişti! Yeni Kostüm: {KOSTUMLER[mevcut_kostum_indeksi]}")

# Oyunu Başlat
pgzrun.go()