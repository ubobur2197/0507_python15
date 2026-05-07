class Talaba:
    def __init__(self, ism, familya, bal):
        self.ism = ism
        self.familya = familya
        self.bal = bal

    def __str__(self):
        return f"{self.ism} {self.familya} - {self.bal} bal"

class Reyting:
    def __init__(self):
        self.talabalar = []

    def add_talaba(self, talaba):
        self.talabalar.append(talaba)

    def remove_talaba(self, ism, familya):
        for talaba in self.talabalar:
            if talaba.ism == ism and talaba.familya == familya:
                self.talabalar.remove(talaba)
                return

    def get_reyting(self):
        self.talabalar.sort(key=lambda x: x.bal, reverse=True)
        return self.talabalar

    def get_talaba_info(self, ism, familya):
        for talaba in self.talabalar:
            if talaba.ism == ism and talaba.familya == familya:
                return talaba
        return None

    def update_talaba(self, ism, familya, bal):
        for talaba in self.talabalar:
            if talaba.ism == ism and talaba.familya == familya:
                talaba.bal = bal
                return

reyting = Reyting()
reyting.add_talaba(Talaba("Ali", "Valiyev", 90))
reyting.add_talaba(Talaba("Vali", "Aliyev", 85))
reyting.add_talaba(Talaba("Shoxrux", "Najmiddinov", 95))
reyting.add_talaba(Talaba("Bobur", "Masharipov", 80))
reyting.add_talaba(Talaba("Jasur", "Tursunov", 92))

print("Talabalar reytingi:")
for talaba in reyting.get_reyting():
    print(talaba)

print("\nTalaba ma'lumotlari:")
talaba = reyting.get_talaba_info("Ali", "Valiyev")
if talaba:
    print(talaba)
else:
    print("Talaba topilmadi")

reyting.update_talaba("Ali", "Valiyev", 96)
print("\nTalaba ma'lumotlari yangilandi:")
talaba = reyting.get_talaba_info("Ali", "Valiyev")
if talaba:
    print(talaba)
else:
    print("Talaba topilmadi")

reyting.remove_talaba("Ali", "Valiyev")
print("\nTalaba o'chirildi:")
talaba = reyting.get_talaba_info("Ali", "Valiyev")
if talaba:
    print(talaba)
else:
    print("Talaba topilmadi")