class India():
    def capital(self):
        print("new delhi is the captal of india")
    def language(self):
        print("hindi is the most widely spoken language of india")
    def type(self):
        print("india is a developing country")
class USA():
    def capital(self):
        print("washington dc is the captal of USA")
    def language(self):
        print("english is the most widely spoken language of USA")
    def type(self):
        print("USA is a developed country")
class Canada():
    def capital(self):
        print("ottawa is the captal of canada")
    def language(self):
        print("english and french are the official languages of canada")
    def type(self):
        print("canada is a developed country")
obj_ind=India()
obj_usa=USA()
obj_canada=Canada()
for country in (obj_ind,obj_usa,obj_canada):
    country.capital()
    country.language()
    country.type()