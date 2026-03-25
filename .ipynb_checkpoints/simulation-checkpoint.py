import time
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
      
class Simulation:

      def __init__(self):
            self.hours = np.arange(0, 24, 0.5)
            self.solarDay = Solar(self.hours)
            self.moistureDay = Moisture(self.hours)
            
      def day(self):
            def drawGraphs(self):
                  self.solarDay.drawSolarGraph()
                  self.moistureDay.drawMoistureGraph()
            self.solarDay.makeLight()
            light = 0
            for hr in self.hours:
                  light += self.solarDay.getLight(int(hr))
                  print(self.moistureDay.getMoisture())
                  self.moistureDay.doDrain()
                  m = self.moistureDay.getMoisture()[1]
                  if (m<0.2):
                        self.moistureDay.addWater(0.6)
            print("Total light: " + str(light))
        
class Solar:

      def __init__(self, hours):
            self.hours = hours
            
      def drawSolarGraph(self):
            fig, ax = plt.subplots(figsize=(8,4))
            ax.plot(self.hours, self.solarLevels)
            plt.xticks(range(0,25))
            plt.show()

      def makeLight(self):
            self.solarLevels = norm.pdf(self.hours, 12, 4)

      def getLight(self, time):
            return self.solarLevels[time]
            
class Moisture:

      def __init__(self, hours):
            self.hours = hours
            self.moisture = [0, 1.0]
            self.drainRate = 0.2

      def drawMoistureGraph(self):
            fig, ax = plt.subplots(figsize=(8,4))
            ax.plot([0,1], self.moisture)
            plt.xticks(np.arange(0, 1, 0.1))
            plt.show()

      def doDrain(self):
            m = self.moisture
            m[0] += m[1] / self.drainRate
            m[1] -= m[1] / self.drainRate
            m[0] -= m[0] / self.drainRate
            self.moisture = m

      def addWater(self, vol):
            self.moisture[1] += vol

      def getMoisture(self):
            return self.moisture

def __main__():
      print("working")
      sim = Simulation()
      sim.day()
      
if __name__ == "__main__":
      __main__()
