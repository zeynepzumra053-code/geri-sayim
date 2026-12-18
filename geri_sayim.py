import time

giris = input("Süre (saniye ya da dk:sn, örn. 90 veya 1:30): ")

if ":" in giris:
    dk, sn = giris.split(":")
    saniye = int(dk) * 60 + int(sn)
else:
    saniye = int(giris)

while saniye > 0:
    dk, sn = divmod(saniye, 60)
    print(f"\r{dk:02d}:{sn:02d}", end="", flush=True)
    time.sleep(1)
    saniye -= 1

print("\rSüre doldu! ⏰")
