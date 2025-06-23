# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "soundfile",
#     "sounddevice",
# ]
# ///

import sounddevice as sd
import soundfile as sf
from time import sleep

data, fs = sf.read("UI_Terminal_CharScroll_LP.wav", always_2d=True)

sd.default.samplerate = 48000


print(data)

for n in range(0, 100):
    sd.play(data)
    sleep(0.036)
    # sd.wait()


sd.stop()
