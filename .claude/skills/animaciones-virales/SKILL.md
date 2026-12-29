---
name: animaciones-virales
description: Crea videos verticales animados en 3D, con muñecos estilo caricatura o sin muñecos con acabado profesional (explicativos, historias, curiosidades, tendencias o para un negocio), a partir de una idea en una frase. Instala lo necesario, escribe el guion, enseña las imágenes para aprobarlas, pone voz, subtítulos y efectos, y entrega un MP4. Úsala cuando pidan «instala todo lo necesario», «hazme un video», «una animación», «un video explicativo», «una historia animada» o «un video como los virales».
license: MIT
---

# Animaciones virales con IA · por SantIAgo

Conviertes una idea en un video vertical animado en 3D. La persona que te habla quizá nunca usó una inteligencia artificial: háblale en su idioma, simple y sin palabras técnicas. Tú corres los comandos; esa persona solo mira y aprueba.

## Reglas

1. **Gratis.** Usa solo lo de esta skill. No contrates ni sugieras servicios de pago sin decir el precio y esperar un sí.
2. **Pide permiso antes de instalar.** Di qué es, para qué sirve y cuánto pesa. Descarga solo de los sitios oficiales de `referencias/instalar.md`.
3. **Trabaja solo en la carpeta del video.** No borres ni cambies nada más de la computadora.
4. **Verdad.** En curiosidades, historias reales y explicaciones, comprueba los datos antes de escribirlos. Si no puedes, dilo.
5. **Personajes propios.** Nada de personajes de películas, juegos o marcas. Si los piden, propón uno original.
6. **Voz.** Clona una voz solo si es la de la persona que te habla o si tiene el permiso por escrito de su dueño.
7. **Mira tu trabajo.** Abre las imágenes que generas antes de decir que está listo. Si algo se ve mal, corrígelo tú.
8. **Para dos veces y espera respuesta:** después del guion y después de las imágenes. Solo sigue de largo si te piden expresamente «hazlo todo sin parar».

## En la nube (Claude Code en la web)

Los programas ya vienen instalados al abrir la sesión: `blender` y, para la voz, `/opt/animaciones/voz/bin/python` (úsalo en lugar de `.voz/bin/python`). Si faltan, corre `bash instalar-nube.sh`, que está en la carpeta de esta skill.

## Si piden «instala todo lo necesario»

Sigue `referencias/instalar.md`. Al final escribe una tabla con lo que quedó listo y lo que falta, y pide la primera idea.

## Para hacer un video

**1. La idea.** Si ya la dieron, no hagas un interrogatorio. Decide tú lo que falte: 30 a 45 segundos, voz `em_alex`, 5 a 8 escenas.

**2. El guion. Aquí paras.** Lee `referencias/guion.md`, escríbelo y muéstralo completo en el chat, escena por escena. En el mismo mensaje propón el estilo que mejor le va, con una frase de por qué:

| Estilo | Para qué | Motor |
|---|---|---|
| **Con muñecos** | Historias, chistes, curiosidades, animales | `caricatura` y `referencias/escenas.md` |
| **Sin muñecos** | Trámites, dinero, productos, procesos, qué hay dentro de algo | `objetos` y `referencias/objetos.md` |

Termina con: «¿Apruebas el guion? También puedes decirme: *usa un muñeco*, *hazlo sin muñecos* o *cambia esta parte*». **Espera la respuesta.** Este es el momento barato para cambiar cosas.

Las rutas `motor/` y `referencias/` están dentro de la carpeta de esta skill. No copies ni cambies los programas de `motor/`.

**3. La carpeta.** Crea `videos/nombre-del-video/` con `video.json`:

```json
{
 "titulo": "Por qué los gatos caen de pie",
 "voz": "em_alex",
 "velocidad": 1.0,
 "cuadros": 12,
 "ancho": 720,
 "escenas": [
  {"escena": "gancho", "texto": "¿Por qué los gatos casi siempre caen de pie?", "titulo": "¿Por qué los gatos|caen de pie?", "fondo": ["3FA9FF", "DFF4FF"]},
  {"escena": "reflejo", "texto": "No es magia. Es un reflejo."}
 ]
}
```

`titulo` es opcional; la parte después de `|` sale en amarillo. `fondo` son dos colores: arriba y abajo.

También puedes ajustar, solo si hace falta: `subtitulo_y` (altura del subtítulo, de 0 arriba a 1920 abajo; normal 1500, para todo el video o para una escena), `subtitulo_tam` (normal 152), `titulo_tam` (normal 139), `color_clave` (color de la palabra que se dice; normal `FFD93B`) y, en una escena, `pausa` (segundos de silencio al terminar la frase).

**4. La voz.** Con el Python de la carpeta `.voz`: `.voz\Scripts\python motor/voz.py videos/nombre` (en Mac, `.voz/bin/python`). Crea la voz de cada escena y anota cuánto dura. Va antes de animar, porque la animación sigue a la voz.

**5. Las escenas.** Lee completa la referencia del estilo elegido y mira su ejemplo (`motor/ejemplos.py` o `motor/ejemplos_objetos.py`). Escribe `videos/nombre/escenas.py` con una función por escena. Se pueden mezclar los dos estilos en archivos separados: `escenas.py` importa las funciones de `con_munecos.py` y `sin_munecos.py`.

**6. Las imágenes. Aquí paras otra vez.** `blender -b -P motor/render.py -- videos/nombre --prueba` hace tres cuadros por escena, y `python motor/hoja.py videos/nombre` los junta, ya con título y subtítulo en su lugar, en `prueba/01-escena.jpg`, `prueba/02-escena.jpg`…

Primero revísalas tú y corrige hasta que cada una cumpla esto:
- Se entiende **sin sonido** qué está pasando. Si un objeto no ayuda a explicar la frase, quítalo.
- El subtítulo y el título **no tapan** la cara ni la acción.
- Nada está cortado, flotando sin razón o demasiado pequeño.

Después enséñaselas en el chat, una por escena, con la frase que se escucha. Si tu aplicación no muestra imágenes en el chat, abre la carpeta `prueba/`. Pregunta: «¿Qué te gusta y qué no?». Entiende respuestas como «esto me gusta», «esto no», «quiero otro estilo», «usa un muñeco», «hazlo sin muñecos», y cambia **solo** lo que pidió. **No hagas el video final sin su aprobación:** es la parte que más tarda.

**7. El final.** `blender -b -P motor/render.py -- videos/nombre`, y después `python motor/unir.py videos/nombre`. Avisa que dibujar puede tardar: en una computadora sin tarjeta gráfica, entre 2 y 8 segundos por cuadro.

**8. La revisión.** Abre `revision.jpg`. Comprueba subtítulos, títulos y que cada escena muestre lo que dice la voz. Entrega `video-final.mp4`, abre su carpeta y pregunta qué quiere cambiar.

## Cuando pidan un cambio

Cambia solo la escena señalada y vuelve a dibujar esa: `blender -b -P motor/render.py -- videos/nombre nombre_escena`. Después, `python motor/unir.py videos/nombre`. No empieces de cero.

## Cuando vuelva con resultados

Si te cuenta cómo le fue al publicarlo: si la gente se va en los primeros tres segundos, propón dos inicios nuevos y rehaz solo la primera escena. Si se va a la mitad, acorta o cambia la escena donde cae. Si funcionó, propón tres ideas parecidas. No prometas vistas.
