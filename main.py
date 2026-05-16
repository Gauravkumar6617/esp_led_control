from machine import Pin

led = Pin(2, Pin.OUT)

print("Type 1 = ON, 0 = OFF")

while True:
    cmd = input("Enter command: ")

    if cmd == "1":
        led.on()
        print("LED ON")

    elif cmd == "0":
        led.off()
        print("LED OFF")
        
