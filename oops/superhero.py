class Superhero:
    name:str
    universe:str


    def set_superhero(self,name,universe):
     self.name=name
     self.universe=universe
    #  print("universe of ",name,"is",universe)


    def walk(self):
     print(self.name," walks")


    def run(self):
        print(self.name," runs")

instance1=Superhero()
instance2=Superhero()
instance3=Superhero()

instance1.set_superhero("Batman","DC")

instance2.set_superhero("Ironman","MARVEL")


instance1.walk()

instance2.run()


