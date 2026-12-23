#!/bin/sh
# Regenera la narración:  PIPER_MODEL=/ruta/es_MX-claude-high.onnx sh hacer-voz.sh
node -e 'for (const g of require("./guion")) console.log(g.id + "|" + g.di)' | while IFS='|' read -r id t; do
  echo "$t" | piper --model "$PIPER_MODEL" --sentence-silence 0.25 --output_file "voz/$id.wav"; done
node tiempos.js
