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
Enlace: **<pega aquí el enlace al video de máximo 5 minutos>**

## Justificación de la tecnología de UI
<Explica qué tecnología elegiste, por qué, y cómo llevas los eventos del hilo monitor al hilo de UI.>

## Decisiones de diseño
<Describe al menos 5 decisiones: p. ej. por qué `Linea` es anidada, cómo resolviste la colisión de
`recargo()`, por qué `Nivel` es Singleton, cómo garantizas que la UI no ejecuta SQL.>

## Decisiones deducidas (pensamiento crítico)
<La especificación NO da las fórmulas cerradas: da ejemplos resueltos (§6 del DOCX) y las pruebas
comparan huellas selladas. Para cada constante o regla deducida (ESCALA de cada subtipo, recargos,
regla de colisión, descuentos, tabla de transiciones, tabla `lineas`), escribe: hipótesis inicial,
ejemplos con los que la contrastaste, prueba que la confirmó y, si la hubo, la respuesta errónea de
un LLM y cómo la detectaste.>

## Capturas
<Inserta capturas de la UI mostrando los 4 estados y una alerta del monitor.>

## Requisitos de entrega
1. Todo en Git salvo el video (su enlace va arriba).
2. Al menos un commit por grupo E02–E16 y etiquetas `s1`, `s2`, `s3`.
3. Diagrama de clases ACTUALIZADO en `diagramas/` y `BITACORA_IA.md` completa.
4. `datos.db` con ≥ 6 cursos, 3 alumnos y 4 inscripciones (una por estado).
5. El docente ejecutará SU copia original de `pruebas_modelo.py`.
