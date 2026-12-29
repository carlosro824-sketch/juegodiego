# Escenas sin muñecos

Objetos con acabado real, luz de estudio y cámara elevada. Se ve serio y profesional: sirve para trámites, dinero, productos, procesos y para mostrar qué hay dentro de algo. Mira `motor/ejemplos_objetos.py`.

```python
from objetos import *

def ahorro(n):
    mesa('EAF0FF')                                  # superficie de estudio y luces
    h = Hoja('PRESUPUESTO', 'DEL MES', ['Casa', 'Comida', 'Ahorro'])
    q = Monedas(((-2.2, 7.6, 9), (-.7, 8.2, 5)))
    def g(f):
        u = f/n                                     # 0 al empezar, 1 al terminar
        camara_mesa(-.28+.2*suave(u), 19-1.5*suave(u))
        h.llenar(u); q.caer(u)
    return g
```

## Dos maneras de grabar

- **`mesa(color)`**: objetos sobre una superficie. `x` derecha, `z` hacia quien mira, `y` altura. Con `alto=19` se ve de x = -4,3 a 4,3 y de z = -11 a 11. `camara_mesa(giro, alto, centro)`: baja `alto` para acercarte, mueve `centro` para seguir la acción.
- **`aire()`**: un objeto que flota sobre el color de `fondo` de `video.json` (usa colores oscuros). `camara_aire(pos, mira)`.

## Objetos listos

| Objeto | Qué hace |
|---|---|
| `Hoja(titulo, sub, filas, color, pos, giro)` | documento; `filas` es un número o una lista de palabras; `.llenar(u, a, paso)` |
| `Calculadora(pos, giro, numero)` | `.escribir(u, f=f)` |
| `Monedas(((x, z, cantidad), …))` | `.caer(u)` |
| `Calendario(pos, giro, color)` | `.marcar(u)` |
| `Sello(palabra, pos, color)` | `.sellar(u)` |
| `Capas([[piezas], …])` | desarma algo de abajo hacia arriba, con `aire()`; `.abrir(u, a, d, sep)` |

`a` dice en qué momento empieza (0 a 1). Cada uno tiene `.e`, para moverlo entero: `caer(h.e, u, 0)`.

## Piezas para construir cualquier otra cosa

`losa((x,y,z), ancho, largo, grueso, mat, radio)` hace placas con esquinas redondas: es la más útil. También `caja`, `bola`, `cil`, `toro`, `tubo`, `texto(t,(x,y,z),tamaño,mat)`, `vacio` y `pega`. Materiales: `mat('1F55FF')`, `METAL()`, `ORO()`, `mat('FFFFFF', alfa=.4)`. Ayudas: `tramo(u, inicio, duración)`, `suave`, `salida`, `rebote`, `visible(objeto, k)`, `caer(objeto, u, inicio)`.

## Para que se vea profesional

1. **Máximo cuatro objetos** y mucho espacio limpio. Un color principal y uno de acento.
2. **El objeto muestra la frase.** «Guarda tus facturas»: facturas que entran en una carpeta. Nada de adornos flotando.
3. **Algo se completa en cada escena:** una barra que se llena, una pieza que encaja, un visto que aparece.
4. Construye lo que falte con piezas simples. No uses logotipos ni documentos oficiales reales.
5. Deja libres arriba (título) y la parte de abajo (subtítulo): la acción va de z = -6 a 6.
6. **Datos legales o de dinero:** confírmalos en la página oficial del país de la persona y dilo si no pudiste.
