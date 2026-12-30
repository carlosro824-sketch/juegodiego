import os, numpy as np
from kokoro_onnx import Kokoro
import soundfile as sf
C = os.path.expanduser('~/.cache/hyperframes/tts/models/')
k = Kokoro(C + 'kokoro-v1.0.onnx', C + 'voices-v1.0.bin')
LINES = ['Puedes pagar tu casa completa...', 'y aun así, perderla.',
 'Un contrato privado no te protege frente a terceros.',
 'Antes de pagar, revisa tres cosas.',
 'Uno: que quien vende sea el dueño en la escritura.',
 'Dos: que esté inscrita en el Registro Público.',
 'Tres: el certificado de libertad de gravamen. Ahí salen hipotecas y embargos.',
 '¿Falta uno? No firmes.',
 '¿Vas a comprar? Llama a Ruz Inmobiliaria, antes de firmar.']
for i, s in enumerate(LINES):
    x, sr = k.create(s, voice='em_alex', speed=1.08, lang='es-419')
    on = np.flatnonzero(np.abs(x) > .01); x = x[max(0, on[0] - 480):on[-1] + 2400]
    sf.write(f'build/v{i}.wav', x, sr); print(i, round(len(x) / sr, 2), s)
