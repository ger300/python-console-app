"""
კონსოლ აპლიკაცია - Python
მოიცავს: კალკულატორი, გამოიცანი რიცხვი, წიგნების მართვა
"""

import random


# ==========================================
# კალკულატორი
# ==========================================

def kalkulatori():
    """კალკულატორის ფუნქცია - ბაზური არითმეტიკული მოქმედებები"""
    print("\n========== კალკულატორი ==========")

    # პირველი რიცხვის შეყვანა
    while True:
        try:
            ricxvi1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
            break
        except ValueError:
            print("❌ შეცდომა! გთხოვთ შეიყვანოთ რიცხვი.")

    # მეორე რიცხვის შეყვანა
    while True:
        try:
            ricxvi2 = float(input("შეიყვანეთ მეორე რიცხვი: "))
            break
        except ValueError:
            print("❌ შეცდომა! გთხოვთ შეიყვანოთ რიცხვი.")

    # ოპერაციის არჩევა
    print("\nაირჩიეთ ოპერაცია:")
    print("  1. შეკრება  (+)")
    print("  2. გამოკლება (-)")
    print("  3. გამრავლება (*)")
    print("  4. გაყოფა   (/)")

    operaciebi = {
        "1": ("შეკრება",    lambda a, b: a + b),
        "2": ("გამოკლება",  lambda a, b: a - b),
        "3": ("გამრავლება", lambda a, b: a * b),
        "4": ("გაყოფა",     None),
    }

    while True:
        archevani = input("შეიყვანეთ ოპერაციის ნომერი (1-4): ").strip()
        if archevani in operaciebi:
            break
        print("❌ არასწორი არჩევანი! შეიყვანეთ 1-დან 4-მდე.")

    saxeli, funqcia = operaciebi[archevani]

    # გაყოფის შემთხვევა
    if archevani == "4":
        if ricxvi2 == 0:
            print("❌ შეცდომა! ნულზე გაყოფა შეუძლებელია.")
            return
        shedegi = ricxvi1 / ricxvi2
    else:
        shedegi = funqcia(ricxvi1, ricxvi2)

    print(f"\n✅ შედეგი: {ricxvi1} ({saxeli}) {ricxvi2} = {shedegi}")


# ==========================================
# გამოიცანი რიცხვი
# ==========================================

def gamoicani_ricxvi():
    """გამოიცანი რიცხვის თამაში - შემთხვევითი რიცხვის გამოცნობა"""
    print("\n========== გამოიცანი რიცხვი ==========")
    print("პროგრამა შეარჩია შემთხვევითი რიცხვი 1-დან 100-მდე.")
    print("გამოიცანი!\n")

    # შემთხვევითი რიცხვის გენერაცია
    samudroo_ricxvi = random.randint(1, 100)
    mcdelobebi = 0
    max_mcdeloba = 7  # მაქსიმალური მცდელობა

    while mcdelobebi < max_mcdeloba:
        # მომხმარებლის შეყვანა
        while True:
            try:
                varaudis = int(input(f"მცდელობა {mcdelobebi + 1}/{max_mcdeloba} - შეიყვანეთ რიცხვი: "))
                if 1 <= varaudis <= 100:
                    break
                print("❌ რიცხვი უნდა იყოს 1-დან 100-მდე!")
            except ValueError:
                print("❌ შეცდომა! გთხოვთ შეიყვანოთ მთელი რიცხვი.")

        mcdelobebi += 1

        if varaudis == samudroo_ricxvi:
            print(f"\n🎉 გილოცავთ! სწორად გამოიცანით {samudroo_ricxvi}!")
            print(f"   მცდელობების რაოდენობა: {mcdelobebi}")
            return
        elif varaudis < samudroo_ricxvi:
            darcha = max_mcdeloba - mcdelobebi
            print(f"⬆️  უფრო მაღალი! დარჩა {darcha} მცდელობა.")
        else:
            darcha = max_mcdeloba - mcdelobebi
            print(f"⬇️  უფრო დაბალი! დარჩა {darcha} მცდელობა.")

    print(f"\n😞 წააგეთ! სწორი პასუხი იყო: {samudroo_ricxvi}")


# ==========================================
# წიგნების მართვა (OOP)
# ==========================================

class Wigni:
    """
    წიგნის კლასი - ინკაფსულაცია პრივატული ატრიბუტებით
    ატრიბუტები: სათაური, ავტორი, გამოცემის წელი
    """

    def __init__(self, satauri: str, avtori: str, gamocemis_weli: int):
        # პრივატული ატრიბუტები (ინკაფსულაცია)
        self.__satauri = satauri
        self.__avtori = avtori
        self.__gamocemis_weli = gamocemis_weli

    # Getters
    @property
    def satauri(self) -> str:
        return self.__satauri

    @property
    def avtori(self) -> str:
        return self.__avtori

    @property
    def gamocemis_weli(self) -> int:
        return self.__gamocemis_weli

    def detalebi(self) -> str:
        """წიგნის დეტალების სტრიქონი"""
        return f"📖 '{self.__satauri}' | ავტორი: {self.__avtori} | წელი: {self.__gamocemis_weli}"

    def __str__(self) -> str:
        return self.detalebi()


class ElektronuliWigni(Wigni):
    """
    ელექტრონული წიგნის კლასი - მემკვიდრეობა Wigni-სგან
    დამატებული ატრიბუტი: ფაილის ფორმატი
    """

    def __init__(self, satauri: str, avtori: str, gamocemis_weli: int, failistiphi: str):
        super().__init__(satauri, avtori, gamocemis_weli)  # მშობელი კლასის init
        self.__failistiphi = failistiphi

    @property
    def failistiphi(self) -> str:
        return self.__failistiphi

    def detalebi(self) -> str:
        """პოლიმორფიზმი - override მშობელი კლასის მეთოდი"""
        bazuri = super().detalebi()
        return f"{bazuri} | ფორმატი: {self.__failistiphi}"


class WignebisManager:
    """
    წიგნების მართვის კლასი
    მეთოდები: დამატება, სიის ჩვენება, ძებნა
    """

    def __init__(self):
        self.__wignebi: list[Wigni] = []  # პრივატული სია

    def wignis_damateba(self, wigni: Wigni) -> None:
        """ახალი წიგნის დამატება სიაში"""
        self.__wignebi.append(wigni)
        print(f"✅ წიგნი დამატებულია: '{wigni.satauri}'")

    def yvela_wignis_chveneba(self) -> None:
        """ყველა წიგნის სიის ჩვენება"""
        if not self.__wignebi:
            print("📭 წიგნების სია ცარიელია.")
            return

        print(f"\n📚 სულ {len(self.__wignebi)} წიგნი:\n")
        for i, wigni in enumerate(self.__wignebi, 1):
            print(f"  {i}. {wigni.detalebi()}")

    def wignis_dzebna(self, satauri: str) -> Wigni | None:
        """წიგნის ძებნა სათაურის მიხედვით (case-insensitive)"""
        satauri_lower = satauri.lower()
        for wigni in self.__wignebi:
            if satauri_lower in wigni.satauri.lower():
                return wigni
        return None

    def wignebi_raodenoba(self) -> int:
        """წიგნების რაოდენობა"""
        return len(self.__wignebi)


def wignebis_martva():
    """წიგნების მართვის კონსოლ ინტერფეისი"""
    print("\n========== წიგნების მართვა ==========")

    manager = WignebisManager()

    # საწყისი მონაცემები (დემო)
    manager.wignis_damateba(Wigni("პატარა მთავარი", "ანტუან დე სენტ-ეგზიუპერი", 1943))
    manager.wignis_damateba(Wigni("ოსტატი და მარგარიტა", "მიხეილ ბულგაკოვი", 1967))
    manager.wignis_damateba(ElektronuliWigni("Python პროგრამირება", "გიდო ვან როსუმი", 2020, "PDF"))

    while True:
        print("\n--- მენიუ ---")
        print("  1. ახალი წიგნის დამატება")
        print("  2. ყველა წიგნის ნახვა")
        print("  3. წიგნის ძებნა სათაურით")
        print("  4. უკან (მთავარ მენიუში)")

        archevani = input("\nარჩევანი: ").strip()

        if archevani == "1":
            # ახალი წიგნის დამატება
            print("\n-- ახალი წიგნის დამატება --")

            while True:
                satauri = input("სათაური: ").strip()
                if satauri:
                    break
                print("❌ სათაური არ შეიძლება იყოს ცარიელი!")

            while True:
                avtori = input("ავტორი: ").strip()
                if avtori:
                    break
                print("❌ ავტორი არ შეიძლება იყოს ცარიელი!")

            while True:
                try:
                    weli = int(input("გამოცემის წელი: "))
                    if 1000 <= weli <= 2025:
                        break
                    print("❌ წელი უნდა იყოს 1000-2025 შორის!")
                except ValueError:
                    print("❌ შეცდომა! შეიყვანეთ მთელი რიცხვი.")

            # ელ. წიგნია?
            el_archevani = input("ელექტრონული წიგნია? (დ/არა): ").strip().lower()
            if el_archevani in ("დ", "დიახ", "yes", "y"):
                formati = input("ფაილის ფორმატი (PDF/EPUB/MOBI): ").strip().upper() or "PDF"
                wigni = ElektronuliWigni(satauri, avtori, weli, formati)
            else:
                wigni = Wigni(satauri, avtori, weli)

            manager.wignis_damateba(wigni)

        elif archevani == "2":
            manager.yvela_wignis_chveneba()

        elif archevani == "3":
            dzieba = input("შეიყვანეთ სათაური (ან ნაწილი): ").strip()
            if not dzieba:
                print("❌ საძიებო ველი ცარიელია!")
                continue
            napovni = manager.wignis_dzebna(dzieba)
            if napovni:
                print(f"\n✅ ნაპოვნია:\n  {napovni.detalebi()}")
            else:
                print(f"❌ წიგნი სათაურით '{dzieba}' ვერ მოიძებნა.")

        elif archevani == "4":
            break
        else:
            print("❌ არასწორი არჩევანი!")


# ==========================================
# მთავარი მენიუ
# ==========================================

def mtavari_meniu():
    """პროგრამის მთავარი მენიუ"""
    print("=" * 45)
    print("   კონსოლ აპლიკაცია - Python პროექტი")
    print("=" * 45)

    while True:
        print("\n📌 მთავარი მენიუ:")
        print("  1. კალკულატორი")
        print("  2. გამოიცანი რიცხვი")
        print("  3. წიგნების მართვა")
        print("  0. გასვლა")

        archevani = input("\nარჩევანი: ").strip()

        if archevani == "1":
            kalkulatori()
        elif archevani == "2":
            gamoicani_ricxvi()
        elif archevani == "3":
            wignebis_martva()
        elif archevani == "0":
            print("\n👋 ნახვამდის!")
            break
        else:
            print("❌ არასწორი არჩევანი! სცადეთ კვლავ.")


# ==========================================
# პროგრამის გაშვება
# ==========================================

if __name__ == "__main__":
    mtavari_meniu()