"""Original Foley and score. No recordings or external samples."""
from pathlib import Path
import wave
import numpy as np

RATE = 48000
rng = np.random.default_rng(505)
mix = np.zeros(RATE * 18)
def cue(start, duration, pitch=250, end_pitch=None, level=.15, decay=4, noise=0):
    u = np.arange(round(duration*RATE))/RATE
    last = pitch if end_pitch is None else end_pitch
    phase = 2*np.pi*(pitch*u + (last-pitch)*u*u/(2*duration))
    oscillator = np.sin(phase) + .22*np.sin(2*phase)+.10*np.sin(3*phase)
    hiss = rng.normal(0, 1, len(u))
    hiss = np.convolve(hiss, np.ones(4)/4, 'same')
    env = np.minimum(1,u/.009)*np.exp(-decay*u/duration)*np.minimum(1,(duration-u)/.025)
    sound = level*env*((1-noise)*oscillator+noise*hiss)
    offset = round(start*RATE)
    n = min(len(u), len(mix)-offset)
    mix[offset:offset+n] += sound[:n]
# Sparse bass and damped resonances; a dry shutter interrupts each pose.
for t, p in [(0,110),(.35,165),(.86,155.6),(2.2,110),(4.18,92.5),(5.04,87.3),(6.62,130.8),(9.85,146.8),(12.1,196),(12.38,246.9),(12.76,293.7),(15.02,98),(16.38,110),(17.27,82.4)]:
    cue(t,.65,p,level=.11)
for t in [3.44,10.99]:
    cue(t,.12,1150,180,.36,5,.70)
    cue(t+.13,.12,410,170,.18,4,.55)
for t in np.arange(7.47,9.75,.155):
    cue(t,.10,980,1380,.23,3,.91)
cue(4.08,.30,240,150,.15)
cue(11.67,.10,622,660,.13)
cue(11.82,.25,830,830,.14)
cue(15.27,.36,320,180,.21,4,.72)
peak = np.max(np.abs(mix))
samples = np.asarray(np.tanh(2.15*mix/peak)*(.72/np.tanh(2.15))*32767, dtype='<i2')
with wave.open(str(Path(__file__).parent/'assets'/'score.wav'), 'wb') as out:
    out.setparams((1,2,RATE,0,'NONE','uncompressed'))
    out.writeframes(samples.tobytes())
