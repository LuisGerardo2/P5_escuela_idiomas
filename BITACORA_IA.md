# Bitácora de uso de IA — Escuela de idiomas

El uso de asistentes de IA está **permitido y debe declararse**. Esta bitácora no se califica por
la cantidad de uso, sino por la **calidad de tu juicio**: qué pediste, qué recibiste, qué estaba mal
y cómo lo comprobaste. Sin bitácora, todo código se considera no declarado.

## 1. Registro de interacciones

| # | Fecha | Grupo | Herramienta | Qué pediste (resumen del prompt) | Qué aceptaste / rechazaste / modificaste y por qué | Evidencia de verificación (prueba, mypy, traza, ejecución) |
|---|---|---|---|---|---|---|
| 1 |17-11-26|E02| Chat gpt |Redondear en python |Acepte usar round| |
| 2 |17-11-26|E02| Chat gpt |Revisa la implementación |Realmente nada más, solo era para verificar que funcionara | |
| 3 |17-11-26|E03| Chat gpt |¿Comó evaluar un texto con una expresion regular en python? y ¿Cúal es la mejor forma de validar que un texto cumpla con un formato en  python?|El uso de re para el uso de patrones en cadenas | |
| 4 |20-11-26|E03| Chat gpt |¿Cómo implementar el método registrar?|Vi el código que me mostró, le pedi que lo explicará y decidí usarlo | |
| 5 |02-12-26|E05| Chat gpt |Revisa el codigo y dime las correcciones correspondientes, solo observaciones, no modifiques codigo (Pegue el codigo del archivo)|Utilizar los setters para poner validaciones     | |
| 6 |03-12-26|E07| Chat gpt |Revisa y analiza el codigo para crear objetos ocupen los metodos para verificar que coincidan en los valores de retorno y no existan errores |Me devolvio<br> alumno = Alumno("Luis", "vargas@gmail.com", Oro())<br> curso1 = Presencial("Hola", 90, 6) <br>curso2 = Presencial("Hola", 90, 6)<br> inscripcion = Inscripcion(alumno, date(2026,12,1), None, estado="ABIERTA")<br>inscripcion.agregar(curso1,2)<br>inscripcion.agregar(curso2,3)<br>print(inscripcion)<br>print(len(inscripcion.lineas))<br>for linea in inscripcion.lineas:<br>print(linea.curso,linea.dias, linea.importe())<br>print(inscripcion.antiguedad(date(2026, 12, 3)))<br>print(inscripcion.estado)<br>print(inscripcion.cambiar_estado(Inscripcion.EN_CURSO))<br>print(inscripcion.estado)<br>Serializar<br>datos = pickle.dumps(inscripcion)<br>recuperada = pickle.loads(datos)<br>print(recuperada)<br>print(recuperada.estado)<br>print(len(recuperada.lineas))<br>print(recuperada.total()) |Correspondio bien la salida <br> INS-0001 ABIERTA 605.47<br>2<br>PRE-0001 Hola ($90.00/día) 2 269.1<br>PRE-0002 Hola ($90.00/día) 3 403.65<br>2<br>INS-0001 ABIERTA 605.47<br>ABIERTA<br>2<br>605.47|
| 7 |03-12-26|E08 y pruebas modelo|Chat gpt|Explicame los siguientes errores|Me dijo sobre error en las importaciones las corregí, implementaciones, errores en el orden de herencia.|Aprobo todas las pruebas hasta ese momento|
| 8 |03-12-26|E09| Gemini   |Buscar un elemento existe en un diccionario, eliminar y obtenerlo  | Usar in para encontrar, como seleccionar uno en especifico y del o pop para eliminar | Tome todo a excepción de Del dado que pop me es más conveniente en este conetexto |
| 9 |03-12-26|E10| Chat gpt |Explica el error y adjunte el error(En resumen el error decia que intentaba acceder a las tuplas generadas por el metodo todos(), en ves de los cursos lo cual por ello no eran objetos |En lugar de obtener la tupla, accede a los cursos directamente accediendo a la variable __cursos |Me dejo utilizar los valores de los cursos  |
| 10|03-12-26|E11| Chat gpt |Según la firma de este metodo cual seria su implementación y porque Que significa def y(self, otra: "Regla") -> "Regla":| Que significa def y(self, otra: "Regla") -> "Regla": El método y() permite combinar dos reglas mediante una conjunción lógica (and), creando una nueva regla que se cumple únicamente cuando ambas son verdaderas.|  Cumplio para lo que era y acepte la implementación, usando casi lo mismo para negar y o  |
| 11|03-12-26|E11| Chat gpt |Segun la firma como debo implementarlo y cual es su proposito def precio_maximo(limite: float) -> Regla:| eturn Regla(lambda c: c.precio_base <= limite) La función precio_maximo() tiene como propósito crear una regla que permita comprobar si el precio base de un curso es menor o igual a un límite establecido.  | Cumple con lo pedido y se utilizo como base para las siguientes   |
| 12|04-12-26|E12|Chat gpt|Como implementar revisar |    |    |
| 13|04-12-26|E13|Gemini|¿Las entidades debiles no llevan primary key?|Sí llevan primary key al pasar al modelo relacional, pero no tienen una clave primaria propia o independiente en el modelo entidad-relación...La clave primaria de una entidad débil se forma combinando:<br>• La clave foránea (FK) de la entidad fuerte de la que depende.<br>• Su clave parcial o discriminador (un atributo propio que distingue los registros dentro de esa misma entidad fuerte)<br>Se decidio combinar curso e inscrición para la clave primaria|   |
| 14|04-12-26|E13|Chat gpt |Verifica si esta bien estructurada la tabla y areas de mejora Le pegue todo el esquema|Me dijo que cambie el RESTRICT DE ON DELETE por UPDATE en curso, dado que si lo mantengo, borraria tambien las inscripciones asociadas a ese curso|    |
| 15|04-12-26|E13|Chat gpt|¿Como crear una conexión con sqlite en python |Me devolvio conexion = sqlite3.connect("datos.db") y lo acepte y lo modifique para poner ruta|    |
|16 |04-12-25|E13|Chat gpt |¿Que es row_factory?|Me dijo que es el atributo para determinar como se representan las filas obtenidas. si se da el valor de sqlite3.Row, puede acceder a los datos segun el nombre de las columnas, sin eso necesitas conocer el orden de las columnas pues accedes mediante la posicion| |
|17 |04-12-25|E13|Chat gpt |Activar llaves foraneas en sqlite|conexion.execute("PRAGMA foreign_keys = ON"). Se ajusta a como estoy haciendo la funcion | |
|18 |04-12-25|E13|Chat gpt |Como implementar esta funcion| Me devuelve varias opciones. Tuvimos una larga conversacion para entender su funcionamiento| |
| | | | | | | |
| | | | | | | |

## 2. Contraejemplos: errores del LLM que detectaste (mínimo 3)

Para cada uno: la afirmación o el código del LLM, por qué era incorrecto según el modelo de objetos
de Booch o la especificación, cómo lo detectaste (prueba sellada, mypy, traza manual) y la corrección.

| # | Grupo | Lo que propuso el LLM | Por qué era incorrecto | Cómo lo detectaste | Corrección aplicada |
|---|---|---|---|---|---|
| 1 |E03|Que en ves de un string devolviera el numero de la clave|Rompia lo ya diseñado en el diagrama|Leyendo el código y el diagrama|Ajuste el valor de retorno |
| 2 |E05| Hacía que devolvieran otro tipo y la implementacion no consideraba la privacidad de los atributos|Rompia el diseño y no respetaba lo que ya esta diseñado|Creando objetos en el mismo documento |Se ajustaron los tipos y se nombro correctamente a los atributos. |
| 3 |EO5|No llamaba correctamente a los metodos recargo de cada capacidad pues llamaba al de Curso en ves de al de cada capacidad. No considero MRO.|Rompia el polimorfismo y daba datos erroneos.|Creando objetos y accediendo a sus metodos para ver sus respuesta o los datos de retorno|Cambiar el orden de la herencia para que llame primero al metodo de la capacidad.                                                                  |
| 4 |E06|Llamaba de manera incorrecta a la clase clave|Utilizaba clave como un objeto de clase Clave cuando era un String lo cual no permitia el uso de sus metodos, ademas de renombrar una importación igual que el parametro del inicializador lo que provoco problemas.|Creando objetos de ese tipo en el mismo archivo.|Se renombro correctamente la importación|

## 3. Deducciones propias (sin IA)

Constantes y reglas que dedujiste de los ejemplos de la especificación (ESCALA, recargos, regla de
colisión, descuentos, transiciones, tabla `lineas`): procedimiento seguido y prueba que lo confirmó.

| Elemento | Hipótesis | Ejemplos usados | Resultado de la prueba |
|---|---|---|---|
|Escala y Recargo |Podemos deducir la formula y crear dos sistemas de ecuaciones lineales. De esa manera podemos seleccionar un metodo para resolver ecuaciones lineales y encontrar el valor de las variables.|Se seleccionaron los dos primeros registros de un subtipo y se representó como ecuacion dado como resultado la siguientes ecuaciones donde S es el valor de la escala y R el valor de recargo <br/>180(1+6/S)(1+R)=269.1 <br/>y<br/>270(1+2/S)(1+R)=341.55<br/>También se considero  <br/>180(1+6S)(1+R)=269.1 <br/>y<br/>270(1+2S)(1+R)=341.55<br/>Dado que tanto la división y multiplicación mantienen la proporcionalidad ambos se consideraron. Se resolvieron por igualación.<br/>| Los dos sistemas de ecuaciones se resolvieron pero solo uno, el de división, cumplió la regla de que la escala debe ser un numero entero, con los valores obtenidos se sustituyeron en la formula y se tomaron de los valores de la tabla del registro que no se tomo en cuenta para el sistema. El resultado coincidio, como nota se observo que la escala resultó ser igual que el maximo valor valido para el atributo, se aplico el mismo metodo para siguientes subtipos.|
|Factor|El factor unicamente es la relación entre el valor del atributo y la escala| El metodo utilizado y mencionado anteriormente nos permitio obtener el valor de la escala del cual depende directament el factor.|El factor encontrado en cada sistema cumplio con las normas durante las pruebas. |
|Colisión|Dado que ambas clases tiene el metodo recargo, se debe redifinir o elegir uno explicitamente.|Dado que son dos capacidades que agregar un nivel de recargo se decidio redifinir el metodo usando en su implementación la suma de recargos de ambas capacidades.|Se probo la hipotesis en una ecuación, lo cual me permitio comprobar que era el camino correcto y obtener la escala con una sola ecuación, dichos resultados se comprobaron sustituyendolos en las otras ecuacuiones. El valor de recargo es de 0.22 |
|Descuentos|Una regla de 3, usando la proporcionalidad para saber cuál |Para 2,000 considerando que es el 100% y si con Plata sale en 1,900, hago la operación 1,900*100/2,000 y el resultado se lo resto a 100 para ver el porcentaje de descuento|Para plata me salio 5% y en Oro 10% |
|Tabla lineas|En una tabla ya no se debe guardar información duplicada, se debe manter la integridad referencial entre los registros.<br>Dado que una linea, su existencia depende de una inscripción se deduce que es una entidad debil.<br/>|Para evitar la duplicidad de información esta tabla se enfoca en conservar la relacion entre la inscripción y curso, dando como resultado un atributo de esta relación que seria el numero de dias  | |
| | | | |
| | | | |

## 4. Declaración

Declaro que puedo explicar y modificar, sin asistencia, cada línea de este repositorio.

Nombre: Luis Gerardo Vargas Puertos Número de control: M21011056  Fecha: 07-12-26
