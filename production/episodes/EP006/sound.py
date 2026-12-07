"""Original Foley and score. No recordings or external samples."""
from pathlib import Path
import wave
import numpy as np

RATE = 48000
rng = np.random.default_rng(606)
mix = np.zeros(RATE * 17)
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
# Fridge motor, rubber door seal, deli punch and a tiny reward fanfare.
u=np.arange(len(mix))/RATE
mix += .010*(np.sin(2*np.pi*72*u)+.22*np.sin(2*np.pi*144*u))*np.minimum(1,u/.22)*np.minimum(1,(17-u)/.22)
for t in [0,3.58,6.14,13.88]:
    cue(t,.32,190,340,.19,3,.43)
    cue(t+.13,.24,456,600,.09,4)
for t in [2.88,5.51,13.0]:
    cue(t,.2,106,56,.36,5,.35)
for t,p in [(.58,261.6),(1.05,329.6),(1.53,293.7),(3.99,261.6),(4.33,329.6),(4.69,293.7),(6.67,261.6),(7.05,329.6),(7.47,392),(9.78,392),(10.22,523.3),(10.47,659.3),(10.72,784),(14.45,261.6),(14.88,329.6),(15.32,293.7),(16.17,196)]:
    cue(t,.46,p,level=.09)
cue(7.05,.23,140,210,.17,3,.77)
cue(9.01,.10,780,134,.45,5,.74)
cue(9.10,.15,358,128,.23,5,.38)
peak = np.max(np.abs(mix))
samples = np.asarray(np.tanh(2.15*mix/peak)*(.72/np.tanh(2.15))*32767, dtype='<i2')
with wave.open(str(Path(__file__).parent/'assets'/'score.wav'), 'wb') as out:
    out.setparams((1,2,RATE,0,'NONE','uncompressed'))
    out.writeframes(samples.tobytes())
