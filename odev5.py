import math

def oku_float(mesaj="Sayı: "):
    while True:
        try:
            return float(input(mesaj))
        except ValueError:
            print("Geçersiz sayı, tekrar dene.")

def iki_sayi():
    return oku_float("1. sayı: "), oku_float("2. sayı: ")
def menu():
    print("İşlemler:")
    print("[1] Toplama        [2] Çıkarma         [3] Çarpma         [4] Bölme")
    print("[5] Üs (pow)       [6] Karekök (sqrt)   [7] Mutlak (fabs)   [8] Log_e (ln)")
    print("[9] Log10          [10] Faktoriyel      [11] Sin            [12] Cos")
    print("[13] Tan           [14] Arcsin           [15] Arccos         [16] Arctan")
    print("[17] Derece→Radyan [18] Radyan→Derece   [19] Ceil           [20] Floor")
    print("[21] GCD (ebob)    [22] LCM             [23] Hipotenüs      [24] Kombinasyon")
    print(" [q] Çıkış")
    return input("Seçim: ").strip().lower()
def calistir():
    while True:
        sec = menu()
        try:
            if sec == "1":
                a, b = iki_sayi(); print("Sonuç:", a + b)
            elif sec == "2":
                a, b = iki_sayi(); print("Sonuç:", a - b)
            elif sec == "3":
                a, b = iki_sayi(); print("Sonuç:", a * b)
            elif sec == "4":
                a, b = iki_sayi(); print("Sonuç:", a / b)
            elif sec == "5":
                a, b = iki_sayi(); print("Sonuç:", math.pow(a, b))
            elif sec == "6":
                a = oku_float();      print("Sonuç:", math.sqrt(a))
            elif sec == "7":
                a = oku_float();      print("Sonuç:", math.fabs(a))
            elif sec == "8":
                a = oku_float("Sayı (ln): "); print("Sonuç:", math.log(a))
            elif sec == "9":
                a = oku_float("Sayı (log10): "); print("Sonuç:", math.log10(a))
            elif sec == "10":
                n = int(oku_float("n (0..): ")); print("Sonuç:", math.factorial(n))
            elif sec == "11":
                d = oku_float("Açı (derece): "); print("Sonuç:", math.sin(math.radians(d)))
            elif sec == "12":
                d = oku_float("Açı (derece): "); print("Sonuç:", math.cos(math.radians(d)))
            elif sec == "13":
                d = oku_float("Açı (derece): "); print("Sonuç:", math.tan(math.radians(d)))
            elif sec == "14":
                x = oku_float("x (-1..1): ");    print("Derece:", math.degrees(math.asin(x)))
            elif sec == "15":
                x = oku_float("x (-1..1): ");    print("Derece:", math.degrees(math.acos(x)))
            elif sec == "16":
                x = oku_float("x: ");            print("Derece:", math.degrees(math.atan(x)))
            elif sec == "17":
                d = oku_float("Derece: ");       print("Radyan:", math.radians(d))
            elif sec == "18":
                r = oku_float("Radyan: ");       print("Derece:", math.degrees(r))
            elif sec == "19":
                a = oku_float();                  print("Sonuç:", math.ceil(a))
            elif sec == "20":
                a = oku_float();                  print("Sonuç:", math.floor(a))
            elif sec == "21":
                a = int(oku_float("a: ")); b = int(oku_float("b: "))
                print("GCD:", math.gcd(a, b))
            elif sec == "22":
                a = int(oku_float("a: ")); b = int(oku_float("b: "))
                # Python 3.9+: math.lcm
                print("LCM:", math.lcm(a, b))
            elif sec == "23":
                a = oku_float("x: "); b = oku_float("y: ")
                print("Hipotenüs:", math.hypot(a, b))
            elif sec == "24":
                n = int(oku_float("n: ")); k = int(oku_float("k: "))
                print("C(n,k):", math.comb(n, k))
                print("P(n,k):", math.perm(n, k))
            elif sec == "q":
                print("Güle güle."); break
            else:
                print("Geçersiz seçim.")
        except ZeroDivisionError:
            print("Hata: Sıfıra bölme.")
        except ValueError as e:
           
            print("Değer hatası:", e)

if __name__ == "__main__":
    calistir()