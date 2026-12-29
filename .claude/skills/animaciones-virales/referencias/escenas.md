# Cómo se hace una escena

Cada escena es una función en `escenas.py`. Recibe `n` (cuántos cuadros dura), arma el decorado y devuelve `g(f)`, que mueve todo en el cuadro `f`.

```python
from caricatura import *

def gancho(n):
    montar(pos=(0,1.2,21), mira=(0,.4,0), lente=36)     # cámara
    piso('7CCB4E'); nb = nubes()                         # decorado
    arbol(-6, PISO, -8, 1.6, 3); arbol(6.5, PISO, -9, 1.8, 8)
    ana = Persona(ropa='8B3DFF', extras={'pelo':'3A241A','gafas':'14161C'}, pos=(-1.7,0,0))
    toby = Animal(color='8C99AD', orejas='caida', bigotes=False, cola='corta', tam=.5, pos=(2.3,0,.6))
    def g(f):
        u = f/n                                          # 0 al empezar, 1 al terminar
        camara((0,1.2,21-2*suave(u)), (0,.4,0))          # se acerca despacio
        ana.pose(f, 'senala'); toby.pose(f, 'habla', mirar=(-.6,.4))
    return g
```

## Medidas

- `x` derecha, `y` arriba, `z` hacia la cámara. El piso está en `PISO` (-5,2).
- Con `pos=(0,1.2,21)` y `lente=36` se ve de x = -3,9 a 3,9 y de y = -5,8 a 8. Lente más alto = más cerca.
- Una `Persona` con `tam=.8` mide 6 de alto. Dos personas juntas: `tam=.62` y x = -1,9 y 1,9.
- **Zona limpia:** el título ocupa y > 5 y el subtítulo va de y = -2,2 a -3,4. Deja la cara y la acción entre y = -2 y 5.
- **Si los pies importan** (aterriza, camina, patea), sube el piso y a todos los que están parados en él, o el subtítulo los tapa: `piso(y=-2.2)` y `pos=(x, 3, z)` en cada personaje. Compruébalo en la prueba.

## Personajes

- `Persona(ropa, piel, pantalon, zapatos, cejas, extras={}, tam, pos)`. Extras, cada uno con su color: `pelo`, `pelo_largo`, `copete`, `monio`, `capucha`, `gorra`, `casco`, `sombrero`, `gafas`, `bigote`, `barba`, `delantal`, `corbata`.
- Poses: `habla`, `duda`, `feliz`, `senala`, `saluda`, `camina`, `sorpresa`, `triste`, `enojo`, `trabaja`. Se cambian por tiempo: `p.pose(f, 'duda' if f/n<.5 else 'feliz')`.
- `Animal(color, panza, orejas='punta'|'caida'|'redonda'|'larga', bigotes, cola, tam, pos)`: gato, perro, oso o conejo. Poses: `parado`, `habla`, `feliz`, `cae`, `camina`, `susto`.
- Moverlos: primero `pose`, después `ir(x, altura, z, giro)`. En `Animal`, `vuelta=3.1416` lo pone de cabeza.

## Piezas para construir cualquier cosa

Colores en hexadecimal sin `#`, con `mat('E3202C')`; `mat('FFF1B0', emi=.5)` brilla; `mat('BFE6FF', alfa=.5)` es transparente.

| Pieza | Uso |
|---|---|
| `caja((x,y,z),(ancho,alto,fondo),mat(c),redondeo,(giros))` | casas, mesas, pantallas, carteles |
| `bola((x,y,z),radio,mat(c),(ex,ey,ez))` | frutas, cabezas, planetas |
| `cil((x,y,z),radio,alto,mat(c),X90,redondeo,radio_arriba)` | vasos, postes, ruedas; `X90` lo pone de pie |
| `toro((x,y,z),radio,grosor,mat(c),X90)` | aros, llantas |
| `tubo([(x,y,z),…],grosor,mat(c))` | mangueras, cuerdas, bigotes, humo |
| `roca((x,y,z),radio,mat(c),semilla)` | piedras, asteroides, arbustos |
| `arbol(x,PISO,z,tamaño,semilla)`, `nubes()`, `piso(color)`, `obrero((x,y,z))` | decorado |
| `texto('HOLA',(x,y,z),tamaño,mat(c))` | letreros dentro de la escena |
| `pega([piezas], vacio((x,y,z)))` | junta varias piezas para moverlas como una sola |

Para mover: `o.location=(x,y,z)`, `o.rotation_euler=(rx,ry,rz)`, `o.scale=(e,e,e)`, `o.hide_render=True`. Ayudas de 0 a 1: `suave(u)` y `rebote(u)`. Azar siempre con `random.seed(número)` al construir, nunca dentro de `g(f)`.

## Para que se vea como los virales

1. **Una sola acción clara por escena**, grande y al centro. Que se entienda sin sonido. Nada de adornos que no explican: si la frase habla del oído, se ve el oído por dentro; no un aro flotando.
2. **Siempre algo en movimiento:** cámara lenta hacia adentro, nubes, humo, gente que respira.
3. **Muestra lo de adentro:** corta el objeto por la mitad, hazlo transparente o ábrelo. Es lo que más engancha en los explicativos.
4. **Exagera** tamaños, caras y caídas.
5. **Tres planos:** algo cerca, el personaje al medio y árboles, casas o montañas atrás.
6. **Colores vivos y pocos.** Que el personaje no tenga el color del fondo.
7. Cambia de lugar o de encuadre en cada escena.

En `motor/ejemplos.py` hay cuatro escenas completas: vender una torre, construir un puente, cruzar la Tierra y el gato que cae.
