from gpiozero import PWMOutputDevice
#from gpiozero.pins.lgpio import LGPIOFactory
from time import sleep

#factory = LGPIOFactory(chip=15)
pwm = PWMOutputDevice(18, frequency=50) #, pin_factory=factory)

try:
    print("start")
    pwm.value = 0.05
    #sleep(2)
    #pwm.value = 0.1
    sleep(5)
    pwm.value = 0.1
    sleep(5)
    print("stop")

finally:
    pwm.off()
    pwm.close()
    print("closed")
