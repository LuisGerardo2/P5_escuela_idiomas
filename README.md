# Escuela de idiomas — ESQUELETO para el estudiante

Miniproyecto individual de 4 semanas · Tecnologías de Programación · Maestría en Sistemas
Computacionales · TecNM, Instituto Tecnológico de Orizaba.

## Dominio
Una escuela de idiomas ofrece cursos presenciales, en línea e intensivos; cobra por días de inscripción activa. Requiere gestionar inscripciones, becas por nivel de alumno y alertar las inscripciones que superen el periodo de pago.

| Elemento | Concreción |
|---|---|
| Base abstracta | `Curso` |
| Subtipos | `Presencial` [PRE], `EnLinea` [LIN], `Intensivo` [INT] |
| Capacidades | `Certificable`, `ConMaterial` (recargos por deducir: §6 del DOCX) |
| Actor | `Alumno` [ALU] con niveles BASICO / PLATA / ORO |
| Transacción | `Inscripcion` [INS] con `Inscripcion.Linea` anidada |
| Catálogo | `OfertaAcademica` |
| Fachada | `ServicioIdiomas` (plazo: 7 días) |

## Instrucciones
```bash
python3.13 -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"            # agrega ,web si usas NiceGUI
pytest                              # 14 pruebas de aceptación (pruebas_modelo.py)
ruff check . && mypy                # calidad: ambos sin errores
python -m escuela_idiomas.app datos.db   # crea la base de demostración
python -m escuela_idiomas.ui.escritorio    # ejecuta tu interfaz
```

## Video de demostración (OBLIGATORIO)
Enlace: https://drive.google.com/file/d/1ULnvRL_LX1rbhOghtqW13QDo6jcJo23i/view?usp=sharing

## Justificación de la tecnología de UI
Tkinter se seleccionó porque está incluido en la biblioteca estándar de Python, así que no requiere instalar dependencias extra y permite crear con facilidad una interfaz de escritorio. También noté que algunos compañeros que optaron por tecnologías web enfrentaron más complicaciones durante el desarrollo, por lo que estimé que Tkinter era una opción más simple y apropiada para el alcance del proyecto.

La comunicación de los eventos entre el hilo del monitor y el de la interfaz se realiza mediante OyenteCola y el método after() de Tkinter, que hace posible revisar los eventos de forma periódica y actualizar la interfaz de manera segura.

## Decisiones de diseño
### Decisiones de diseño

Se definió `Linea` como una clase anidada dentro de `Inscripcion` porque depende de esta para existir, representando así una composición. Además, las líneas se devuelven mediante una tupla para evitar que se modifiquen directamente desde el exterior.
Para resolver la colisión de `recargo()` por la herencia múltiple, se decidió redefinir este método en `Intensivo`, sumando los recargos de `Certificable` y `ConMaterial`, sin depender del orden de resolución de métodos (MRO).
Se implementó el patrón Singleton en `Nivel` para tener una única instancia por cada nivel (`Basico`, `Plata` y `Oro`), evitando crear objetos innecesarios que representan el mismo descuento.

Se decidió que la interfaz gráfica se comunique exclusivamente mediante `Controlador`, evitando que ejecute SQL o implemente lógica de negocio. Para recibir los eventos del monitor se utilizó `OyenteCola` junto con `after()` de Tkinter.

Se utilizaron `Lock` en `Clave` y `RLock` en `Inscripcion` para evitar condiciones de carrera. Debido a que los candados no son serializables, se excluyen al realizar el respaldo y se recrean al restaurarlo.

Se integró `Regla` en `OfertaAcademica.buscar()` para aprovechar la programación funcional y combinar los criterios de búsqueda sin duplicar la lógica de filtrado.

Finalmente, se agregaron los métodos `detalle_inscripcion()`, `filtrar_cursos()` y `acciones_inscripcion()` en `Controlador` para facilitar la consulta de registros, el filtrado de cursos y la selección de transiciones válidas desde la interfaz gráfica.
## Decisiones deducidas (pensamiento crítico)
Escalas y recargos. Se plantearon sistemas de ecuaciones que contemplaban la multiplicación y la división del atributo por la escala. Se resolvieron por igualación y se seleccionó la fórmula cuyo resultado era una escala entera. Los resultados se comprobaron con los demás ejemplos y las pruebas selladas.

Factor. Se dedujo que corresponde a uno más el cociente entre el atributo y su escala. Se generalizó en Curso para evitar duplicar código.

Regla de colisión. Se sumaron los recargos de ambas capacidades, obteniendo un 22 %, y se comprobó el resultado mediante las ecuaciones. Se ajustaron las propuestas del LLM que no consideraban correctamente el MRO.

Descuentos. Los descuentos se obtuvieron aplicando una regla de tres: Básico (0 %), Plata (5 %) y Oro (10 %).

Tabla de transiciones. Se tomó como referencia un proyecto previo y se estableció que las inscripciones solo pueden avanzar de estado. ABIERTA puede pasar a EN_CURSO o CANCELADA, mientras que EN_CURSO puede cambiar a CERRADA o CANCELADA; estos dos últimos corresponden a estados terminales.

Tabla lineas. Se consideró una entidad débil, cuya clave primaria está compuesta por las claves foráneas de inscripción y curso para impedir duplicados. Se comprobó que los días sean números enteros mayores o iguales a uno. Se aplicó ON DELETE CASCADE para inscripciones, ON DELETE RESTRICT para cursos y ON UPDATE CASCADE para ambas claves.

## Capturas
![5 inscripciones en 4 estados](./pruebas/estados.jpeg)

![Alerta por iniciar inscripción](./pruebas/alerta.jpeg)

## Requisitos de entrega
1. Todo en Git salvo el video (su enlace va arriba).
2. Al menos un commit por grupo E02–E16 y etiquetas `s1`, `s2`, `s3`.
3. Diagrama de clases ACTUALIZADO en `diagramas/` y `BITACORA_IA.md` completa.
4. `datos.db` con ≥ 6 cursos, 3 alumnos y 4 inscripciones (una por estado).
5. El docente ejecutará SU copia original de `pruebas_modelo.py`.
