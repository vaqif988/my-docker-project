# Kalori dəyərləri (100 qram üçün)
kaloriler = {
    "alma": 52,
    "banan": 89,
    "çiyələk": 32,
    "armud": 57,
    "ananas": 50,
    "gilaş": 63,
    "kivi": 41,
    "avokado": 160
}

def meyve_sec():
    print("Mövcud meyvələr:")
    for i, meyve in enumerate(kaloriler.keys(), 1):
        print(f"{i}. {meyve.title()}")

    secim = input("Meyvənin adını daxil et (məs: alma): ").lower()

    if secim not in kaloriler:
        print("Bu meyvə siyahıda yoxdur.")
        return None, 0

    try:
        qram = float(input(f"{secim.title()} meyvəsindən neçə qram yedin? "))
    except ValueError:
        print("Zəhmət olmasa rəqəm daxil et.")
        return None, 0

    kalori = (kaloriler[secim] / 100) * qram
    return secim, kalori

def main():
    total = 0
    while True:
        secim, kalori = meyve_sec()
        if secim:
            print(f"{secim.title()} üçün kalori: {kalori:.2f} kcal")
            total += kalori

        davam = input("Başqa meyvə əlavə etmək istəyirsən? (h/y): ").lower()
        if davam != 'h':
            break

    print(f"\nCəmi kalori: {total:.2f} kcal")

if __name__ == "__main__":
    main()

