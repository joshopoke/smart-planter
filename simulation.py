import time
import random
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
      
class Simulation:

      def __init__(self):
            self.hours = np.arange(0, 24, 0.5)
            self.solarDay = Solar(self.hours)
            self.moistureDay = Moisture(self.hours)

      def drawGraphs(self):
            self.solarDay.drawSolarGraph()
            self.moistureDay.drawMoistureGraph()
            
      def day(self):
            self.solarDay.makeLight()
            light = 0                                                   #Track total light received
            for hr in self.hours:
                  light += self.solarDay.getLight(int(hr))     #Add light per hour
                  self.hour()
            print("Total light: " + str(light))
            data = [self.solarDay.getLight(), self.moistureDay.getMoisture()]
            return data

      def hour(self):
            self.moistureDay.doDrain()                   #Drain water
            m = self.moistureDay.getMoisture()[1]
            if (m<0.2):
                  self.moistureDay.addWater(0.6)      #If the water level reaches a certain threshold, add water to system
        
class Solar:

      def __init__(self, hours):
            self.hours = hours
            random.seed()
            self.cloudiness = random.uniform(0, 0.6)        #Generate random cloudiness variable for a day
            
      def drawSolarGraph(self):
            fig, ax = plt.subplots(figsize=(8,4))
            ax.plot(self.hours, self.solarLevels)
            plt.xticks(range(0,25))
            plt.show()

      def makeLight(self):
            self.solarLevels = norm.pdf(self.hours, 12, 4)        #Create a normal distribution for sunlight between 00:00 and 23:00
            for x in range(0, len(self.solarLevels)):
                  variance = random.random() * self.cloudiness    #Adjust with random variance as well as generated cloudiness variable
                  self.solarLevels[x] *= 1 - variance

      def getLight(self):
            return self.solarLevels
                        
      def getLight(self, time):
            return self.solarLevels[time]
            
class Moisture:

      def __init__(self, hours):
            self.hours = hours
            self.moisture = [0, 1.0]      #Two array elements for two moisture sensors
            self.drainRate = 0.2          #How quickly water passes through the system
            self.waterLevel = 1.0        #Water level of supply tank
            self.absorptionRate = 0.2  #How much water is retained by the plants

      def drawMoistureGraph(self):
            fig, ax = plt.subplots(figsize=(8,4))
            ax.plot([0,1], self.moisture)
            plt.xticks(np.arange(0, 1, 0.1))
            plt.yticks(np.arange(0, 1, 0.1))
            plt.show()

      def doDrain(self):
            m = self.moisture             
            m[0] += m[1] * self.drainRate       
            m[1] -= m[1] * self.drainRate        #Drain from top moisture sensor to bottom
            drained = m[0] * self.drainRate
            m[0] -= drained                          #Drain out bottom of system
            self.waterLevel += drained * self.absorptionRate      #Used water is readded to supply, minus some amount that is retained by the plants
            self.moisture = m

      def addWater(self, vol):
            self.moisture[1] += vol       #Add water to top of system
            self.waterLevel -= vol         #Take from water supply

      def getMoisture(self):
            return self.moisture

def __main__():
      sim = Simulation()
      sim.day()
      
if __name__ == "__main__":
      __main__()
