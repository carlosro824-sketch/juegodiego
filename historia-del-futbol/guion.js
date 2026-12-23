// EL GUION: `di` es lo que lee la voz (con ortografía fonética donde hace falta); `sub` corrige palabras para el subtítulo.
module.exports = [
  { id: 'intro', di: '¿Quién inventó el futbol? La respuesta empieza hace miles de años.' },
  { id: 'china', di: 'En China, los soldados jugaban cuyú: pateaban una pelota de cuero hasta meterla en una red.', sub: { 'cuyú:': 'cuju:' } },
  { id: 'meso', di: 'En Mesoamérica existía otro juego, aún más antiguo. Golpeaban una bola de hule con la cadera.' },
  { id: 'medieval', di: 'En la Inglaterra medieval, pueblos enteros se peleaban por un balón. Era tan caótico que en 1314 lo prohibieron en Londres.' },
  { id: 'escuelas', di: 'En el siglo diecinueve, las escuelas inglesas lo hicieron deporte. El problema: cada una tenía sus reglas.', sub: { 'diecinueve,': 'XIX,' } },
  { id: 'taberna', di: 'Hasta que en octubre de 1863, varios clubes se reunieron en una taberna de Londres y fundaron la Asociación de Futbol. ¡Así nació el futbol moderno!' },
  { id: 'regla', di: 'La gran regla: prohibido correr con el balón en las manos. Quienes no aceptaron tomaron otro camino: el rugby.' },
  { id: 'partido', di: 'En 1872, Escocia e Inglaterra jugaron el primer partido oficial entre selecciones. Terminó cero a cero.' },
  { id: 'mundo', di: 'Después, marineros y obreros británicos llevaron el balón por el mundo.' },
  { id: 'mundial', di: 'En 1904 nació la FIFA. Y en 1930, Uruguay organizó y ganó el primer Mundial.' },
  { id: 'final', di: 'Así, un juego milenario es hoy el deporte más popular del planeta. Y todo empezó pateando una pelota.' },
];
