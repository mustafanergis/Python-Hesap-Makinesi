print()
def HesapMakinesi():
    print(">"*30,"<"*29)
    print("     Python Hesap Makinesine Hoş Geldiniz (7 İşlem) ^_^     ")
    print(">"*30,"<"*29)
    print()
    while True:
        print("0: >>>>>>ÇIKIŞ YAP<<<<<<")
        print("1: BÖLME      İŞLEMİ (/)")
        print("2: ÇARPMA     İŞLEMİ (*)")
        print("3: TOPLAMA    İŞLEMİ (+)")
        print("4: ÇIKARTMA   İŞLEMİ (-)")
        print("5: MOD ALMA   İŞLEMİ (%)")
        print("6: ÜST ALMA   İŞLEMİ (**)")
        print("7: TAM BÖLME  İŞLEMİ (//)")
        print()
        select=input("Yapmak istediğiniz işlemi seçiniz (0/1/2/3/4/5/6/7):")
        if select == '0':
            print("----------------------------------------------------")
            print(">>>>>>>>>>>Çıkış yapıldı. Güle Güle (^_^)<<<<<<<<<<<")
            print("----------------------------------------------------")
            break
        if select not in ('1', '2', '3', '4', '5', '6', '7'):
            print("! Hata: Geçersiz giriş. Lütfen 0 ile 7 arasında bir sayı giriniz.")
            continue

        try:
            sayı1=float(input("Birinci sayıyı giriniz: "))
            sayı2=float(input("İkinci  sayıyı giriniz: "))
        except ValueError:
            print("! Hata: Gersiz format. Lütfen geçerli bir sayı giriniz.")
            continue
        result = 0
        if select == '1':
            if sayı2 == 0:
                print("! Hata: Bir sayı sıfıra bölünemez.")
                continue
            result = sayı1 / sayı2
            sembol = "/"
        elif select == '2':
            result = sayı1 * sayı2
            sembol = "*"
        elif select == '3':
            result = sayı1 + sayı2
            sembol = "+"
        elif select == '4':
            result = sayı1 - sayı2
            sembol = "-"
        elif select == '5':
            result = sayı1 % sayı2
            sembol = "%"
        elif select == '6':
            result = sayı1 ** sayı2
            sembol = "**"
        elif select == '7':
            if sayı2 == 0:
                print("! Hata: Bir sayı sıfıra bölünemez.")
                continue
            result = sayı1 // sayı2
            sembol = "//"

        print("-" * 44)
        print(f"İşlem sonucu: {sayı1} {sembol} {sayı2} = {result:.2f}")
        print("-"*44)
HesapMakinesi()