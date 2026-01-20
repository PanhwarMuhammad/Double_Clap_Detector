import time
from clapDetector import ClapDetector, printDeviceInfo
import winsound
import threading
import os

# Muhammad Panhwar
# 16 January 2026

print("""
      --------------------------------
      Initiating the program:
      -------------------------------
      """)

printDeviceInfo()

thresholdBias = 6000
lowcut=200          #< increase this to make claps detection more strict 
highcut=3200       #< decrease this to make claps detection more strict

clapDetector = ClapDetector(inputDevice=-1, logLevel=10)
clapDetector.initAudio()

try:
   while True:
      audioData = clapDetector.getAudio()
 
      result = clapDetector.run(thresholdBias=thresholdBias, lowcut=lowcut, highcut=highcut, audioData=audioData)
      resultLength = len(result)
      if resultLength == 2:
            print(f"Double clap detected! bias {thresholdBias}, lowcut {lowcut}, and highcut {highcut}")
            os.system(r"automation\\aag.mp3") 
            
            #in case you want to save the recording of the claps for ML data collection
            #clapDetector.saveAudio(folder="./")
            
      time.sleep(1/60)

except KeyboardInterrupt:
   print("Exited gracefully")
except Exception as e:
   print(f"error: {e}")
finally:
   clapDetector.stop()