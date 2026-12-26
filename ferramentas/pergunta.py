"""Dá entonação de pergunta à frase final: pausa antes de "Pedrão" e voz subindo no "VI" de "sobrevive?".
uso: python3 ferramentas/pergunta.py entrada.wav saida.wav   (ajustado para a gravação base 3226d65e)"""
import sys, parselmouth as pm
from parselmouth.praat import call
e, s = sys.argv[1], sys.argv[2]
som = pm.Sound(e)
man = call(som, "To Manipulation", 0.01, 60, 400)
tom = call(man, "Extract pitch tier")
call(tom, "Remove points between", 1.20, som.duration)
for t, hz in [(1.22, 135), (1.36, 150), (1.52, 140), (1.72, 135), (1.86, 165), (1.95, 250), (2.03, 290), (2.10, 235), (2.22, 215)]: call(tom, "Add point", t, hz)
call([tom, man], "Replace pitch tier")
dur = call("Create DurationTier", "d", 0, som.duration)
for t, f in [(0, 1), (1.18, 1), (1.19, 1.15), (1.80, 1.15), (1.84, 1.55), (2.04, 1.55), (2.08, 1.25), (som.duration, 1.25)]: call(dur, "Add point", t, f)
call([dur, man], "Replace duration tier")
out = call(man, "Get resynthesis (overlap-add)")
sr = int(out.sampling_frequency); x = out.values[0]; corte = int(1.05 * sr)
import numpy as np, soundfile as sf
x = np.concatenate([x[:corte], np.zeros(int(.22 * sr)), x[corte:]])
x *= min(1, .97 / max(abs(x).max(), 1e-9))
sf.write(s, x, sr, subtype="PCM_16")
