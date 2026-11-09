# TODO — Escuela de idiomas

Total: **146** tareas en 16 grupos.

| Grupo | Tema | Tareas | Semana |
|---|---|---|---|
| E01 | Configuración del proyecto | 3 | 1 |
| E02 | Contrato raíz (abstracción) | 4 | 1 |
| E03 | Clave (identidad) | 3 | 1 |
| E04 | Clase base abstracta | 7 | 1 |
| E05 | Subtipos y capacidades (herencia múltiple) | 30 | 2 |
| E06 | Actor y niveles (Singleton) | 15 | 2 |
| E07 | Transacción, estados y composición | 16 | 2 |
| E08 | Totales | 4 | 2 |
| E09 | Catálogo (agregación) | 8 | 3 |
| E10 | Tipos anidados y locales | 1 | 3 |
| E11 | Programación funcional | 8 | 3 |
| E12 | Concurrencia y monitor | 8 | 3 |
| E13 | Persistencia SQLite | 15 | 4 |
| E14 | Respaldo pickle | 5 | 4 |
| E15 | Servicio y eventos | 15 | 4 |
| E16 | Reportes | 4 | 4 |

## Detalle

| Grupo | Archivo | Línea | Tarea |
|---|---|---|---|
| E01 | `escuela_idiomas/__init__.py` | 13 | implementar `info` |
| E01 | `pyproject.toml` | 6 | escribe tu nombre y correo institucional |
| E01 | `pyproject.toml` | 11 | conserva sólo la tecnología de UI que elijas (tkinter viene con Python) |
| E02 | `escuela_idiomas/modelo/contrato.py` | 25 | implementar `Tarifable.cotizar` |
| E02 | `escuela_idiomas/modelo/contrato.py` | 30 | implementar `Tarifable.cotizar_con_iva` |
| E02 | `escuela_idiomas/modelo/contrato.py` | 40 | implementar `Tarifable.redondear` |
| E02 | `escuela_idiomas/modelo/contrato.py` | 46 | implementar `Tarifable.moneda` |
| E03 | `escuela_idiomas/modelo/clave.py` | 20 | implementar `Clave.es_valida` |
| E03 | `escuela_idiomas/modelo/clave.py` | 30 | implementar `Clave.siguiente` |
| E03 | `escuela_idiomas/modelo/clave.py` | 36 | implementar `Clave.registrar` |
| E04 | `escuela_idiomas/modelo/elemento.py` | 23 | implementar `Curso.__init__` |
| E04 | `escuela_idiomas/modelo/elemento.py` | 29 | implementar `Curso.clave` |
| E04 | `escuela_idiomas/modelo/elemento.py` | 35 | implementar `Curso.nombre` |
| E04 | `escuela_idiomas/modelo/elemento.py` | 40 | implementar `Curso.nombre` |
| E04 | `escuela_idiomas/modelo/elemento.py` | 46 | implementar `Curso.precio_base` |
| E04 | `escuela_idiomas/modelo/elemento.py` | 51 | implementar `Curso.precio_base` |
| E04 | `escuela_idiomas/modelo/elemento.py` | 73 | implementar `Curso._calcular` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 78 | implementar `Curso.copiar` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 88 | implementar `Curso.crear` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 110 | valor por deducir de los ejemplos (§6) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 113 | implementar `Certificable.recargo` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 117 | implementar `Certificable.etiquetas` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 124 | valor por deducir de los ejemplos (§6) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 127 | implementar `ConMaterial.recargo` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 131 | implementar `ConMaterial.etiquetas` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 138 | declarar las capacidades que hereda y su orden (§6 y prueba 05) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 143 | valor por deducir de los ejemplos (§6) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 146 | implementar `Presencial.__init__` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 152 | implementar `Presencial.horas_semana` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 157 | implementar `Presencial.horas_semana` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 162 | implementar `Presencial.factor` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 166 | implementar `Presencial.valor_atributo` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 173 | declarar las capacidades que hereda y su orden (§6 y prueba 05) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 178 | valor por deducir de los ejemplos (§6) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 181 | implementar `EnLinea.__init__` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 187 | implementar `EnLinea.sesiones` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 192 | implementar `EnLinea.sesiones` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 197 | implementar `EnLinea.factor` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 201 | implementar `EnLinea.valor_atributo` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 208 | declarar las capacidades que hereda y su orden (§6 y prueba 05) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 213 | valor por deducir de los ejemplos (§6) |
| E05 | `escuela_idiomas/modelo/elemento.py` | 216 | implementar `Intensivo.__init__` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 222 | implementar `Intensivo.nivel_mcer` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 227 | implementar `Intensivo.nivel_mcer` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 232 | implementar `Intensivo.factor` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 236 | implementar `Intensivo.valor_atributo` |
| E05 | `escuela_idiomas/modelo/elemento.py` | 241 | implementar `Intensivo.recargo` |
| E06 | `escuela_idiomas/modelo/actor.py` | 22 | implementar `Nivel.__new__` |
| E06 | `escuela_idiomas/modelo/actor.py` | 32 | implementar `Nivel.desde_nombre` |
| E06 | `escuela_idiomas/modelo/actor.py` | 46 | implementar `Basico.descuento` |
| E06 | `escuela_idiomas/modelo/actor.py` | 57 | implementar `Plata.descuento` |
| E06 | `escuela_idiomas/modelo/actor.py` | 68 | implementar `Oro.descuento` |
| E06 | `escuela_idiomas/modelo/actor.py` | 81 | implementar `Alumno.__init__` |
| E06 | `escuela_idiomas/modelo/actor.py` | 87 | implementar `Alumno.desde_texto` |
| E06 | `escuela_idiomas/modelo/actor.py` | 92 | implementar `Alumno.clave` |
| E06 | `escuela_idiomas/modelo/actor.py` | 97 | implementar `Alumno.nombre` |
| E06 | `escuela_idiomas/modelo/actor.py` | 102 | implementar `Alumno.nombre` |
| E06 | `escuela_idiomas/modelo/actor.py` | 107 | implementar `Alumno.correo` |
| E06 | `escuela_idiomas/modelo/actor.py` | 112 | implementar `Alumno.correo` |
| E06 | `escuela_idiomas/modelo/actor.py` | 117 | implementar `Alumno.nivel` |
| E06 | `escuela_idiomas/modelo/actor.py` | 122 | implementar `Alumno.nivel` |
| E06 | `escuela_idiomas/modelo/actor.py` | 127 | implementar `Alumno.descuento` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 26 | traducir el diagrama de estados (§6) a una tabla de transiciones |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 33 | implementar `Inscripcion.Linea.__init__` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 39 | implementar `Inscripcion.Linea.contenedora` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 44 | implementar `Inscripcion.Linea.curso` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 49 | implementar `Inscripcion.Linea.dias` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 65 | implementar `Inscripcion.__init__` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 70 | implementar `Inscripcion.clave` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 75 | implementar `Inscripcion.alumno` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 80 | implementar `Inscripcion.fecha` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 85 | implementar `Inscripcion.estado` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 91 | implementar `Inscripcion.lineas` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 96 | implementar `Inscripcion.agregar` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 101 | implementar `Inscripcion._restaurar_linea` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 110 | implementar `Inscripcion.cambiar_estado` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 115 | implementar `Inscripcion.antiguedad` |
| E07 | `escuela_idiomas/modelo/transaccion.py` | 144 | implementar `Inscripcion.__str__` |
| E08 | `escuela_idiomas/modelo/transaccion.py` | 54 | implementar `Inscripcion.Linea.importe` |
| E08 | `escuela_idiomas/modelo/transaccion.py` | 120 | implementar `Inscripcion.subtotal` |
| E08 | `escuela_idiomas/modelo/transaccion.py` | 125 | implementar `Inscripcion.descuento` |
| E08 | `escuela_idiomas/modelo/transaccion.py` | 130 | implementar `Inscripcion.total` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 15 | implementar `OfertaAcademica.__init__` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 20 | implementar `OfertaAcademica.agregar` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 25 | implementar `OfertaAcademica.obtener` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 29 | implementar `OfertaAcademica.quitar` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 34 | implementar `OfertaAcademica.todos` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 38 | implementar `OfertaAcademica.__len__` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 47 | implementar `OfertaAcademica.buscar` |
| E09 | `escuela_idiomas/modelo/catalogo.py` | 52 | implementar `OfertaAcademica.ordenados` |
| E10 | `escuela_idiomas/modelo/catalogo.py` | 67 | implementar `OfertaAcademica.resumen_por_tipo` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 23 | implementar `Regla.__call__` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 28 | implementar `Regla.y` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 33 | implementar `Regla.o` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 38 | implementar `Regla.negar` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 47 | implementar `precio_maximo` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 53 | implementar `de_tipo` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 59 | implementar `filtrar` |
| E11 | `escuela_idiomas/funcional/reglas.py` | 65 | implementar `aplicar` |
| E12 | `escuela_idiomas/concurrencia/tarea.py` | 15 | implementar `TareaPeriodica.__init__` |
| E12 | `escuela_idiomas/concurrencia/tarea.py` | 20 | implementar `TareaPeriodica.run` |
| E12 | `escuela_idiomas/concurrencia/tarea.py` | 25 | implementar `TareaPeriodica.detener` |
| E12 | `escuela_idiomas/servicio/servicio.py` | 39 | implementar `ServicioIdiomas.Monitor.__init__` |
| E12 | `escuela_idiomas/servicio/servicio.py` | 43 | implementar `ServicioIdiomas.Monitor.ejecutar` |
| E12 | `escuela_idiomas/servicio/servicio.py` | 125 | implementar `ServicioIdiomas.revisar` |
| E12 | `escuela_idiomas/servicio/servicio.py` | 129 | implementar `ServicioIdiomas.iniciar_monitor` |
| E12 | `escuela_idiomas/servicio/servicio.py` | 133 | implementar `ServicioIdiomas.detener_monitor` |
| E13 | `escuela_idiomas/persistencia/conexion.py` | 42 | implementar `abrir` |
| E13 | `escuela_idiomas/persistencia/conexion.py` | 49 | implementar `transaccion` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 55 | implementar `RepositorioCurso.guardar` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 60 | implementar `RepositorioCurso.guardar_varios` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 64 | implementar `RepositorioCurso.obtener` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 68 | implementar `RepositorioCurso.todos` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 73 | implementar `RepositorioCurso._mapear` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 81 | implementar `RepositorioAlumno.guardar` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 85 | implementar `RepositorioAlumno.obtener` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 89 | implementar `RepositorioAlumno.todos` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 93 | implementar `RepositorioAlumno._mapear` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 112 | implementar `RepositorioInscripcion.guardar` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 116 | implementar `RepositorioInscripcion.obtener` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 120 | implementar `RepositorioInscripcion.todos` |
| E13 | `escuela_idiomas/persistencia/repositorios.py` | 125 | implementar `RepositorioInscripcion._mapear` |
| E14 | `escuela_idiomas/modelo/transaccion.py` | 135 | implementar `Inscripcion.__getstate__` |
| E14 | `escuela_idiomas/modelo/transaccion.py` | 140 | implementar `Inscripcion.__setstate__` |
| E14 | `escuela_idiomas/persistencia/respaldo.py` | 16 | implementar `respaldar` |
| E14 | `escuela_idiomas/persistencia/respaldo.py` | 26 | implementar `restaurar` |
| E14 | `escuela_idiomas/servicio/servicio.py` | 142 | implementar `ServicioIdiomas.respaldar` |
| E15 | `escuela_idiomas/eventos/oyentes.py` | 26 | implementar `OyenteMemoria.notificar` |
| E15 | `escuela_idiomas/eventos/oyentes.py` | 37 | implementar `OyenteCola.notificar` |
| E15 | `escuela_idiomas/eventos/oyentes.py` | 42 | implementar `OyenteCola.pendientes` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 61 | implementar `ServicioIdiomas.__enter__` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 70 | implementar `ServicioIdiomas.__exit__` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 75 | implementar `ServicioIdiomas.suscribir` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 79 | implementar `ServicioIdiomas._emitir` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 84 | implementar `ServicioIdiomas.registrar_curso` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 88 | implementar `ServicioIdiomas.registrar_alumno` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 92 | implementar `ServicioIdiomas.alumnos` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 97 | implementar `ServicioIdiomas.abrir` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 101 | implementar `ServicioIdiomas.agregar_linea` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 105 | implementar `ServicioIdiomas.cambiar_estado` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 110 | implementar `ServicioIdiomas.inscripciones` |
| E15 | `escuela_idiomas/servicio/servicio.py` | 114 | implementar `ServicioIdiomas._requerir` |
| E16 | `escuela_idiomas/servicio/servicio.py` | 148 | implementar `ServicioIdiomas.conteo_por_estado` |
| E16 | `escuela_idiomas/servicio/servicio.py` | 153 | implementar `ServicioIdiomas.ingresos_por_tipo` |
| E16 | `escuela_idiomas/servicio/servicio.py` | 158 | implementar `ServicioIdiomas.top_cursos` |
| E16 | `escuela_idiomas/servicio/servicio.py` | 163 | implementar `ServicioIdiomas.ticket_promedio` |
