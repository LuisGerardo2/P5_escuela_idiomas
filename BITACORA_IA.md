# Bitácora de uso de IA — Escuela de idiomas

El uso de asistentes de IA está **permitido y debe declararse**. Esta bitácora no se califica por
la cantidad de uso, sino por la **calidad de tu juicio**: qué pediste, qué recibiste, qué estaba mal
y cómo lo comprobaste. Sin bitácora, todo código se considera no declarado.

## 1. Registro de interacciones

| # | Fecha | Grupo | Herramienta | Qué pediste (resumen del prompt) | Qué aceptaste / rechazaste / modificaste y por qué | Evidencia de verificación (prueba, mypy, traza, ejecución) |
|---|---|---|---|---|---|---|
| 1 | 17-11-26|E02|Chat gpt |Redondear en python |Acepte usar round| |
| 2 | 17-11-26|E02|Chat gpt |Revisa la implementación |Realmente nada más, solo era para verificar que funcionara | |
| 3|17-11-26|E03|Chat gpt|¿Comó evaluar un texto con una expresion regular en python? y ¿Cúal es la mejor forma de validar que un texto cumpla con un formato en  python?|El uso de re para el uso de patrones en cadenas | |
| 4|20-11-26|E03|Chat gpt |¿Cómo implementar el método registrar?|Vi el código que me mostró, le pedi que lo explicará y decidí usarlo | |


## 2. Contraejemplos: errores del LLM que detectaste (mínimo 3)

Para cada uno: la afirmación o el código del LLM, por qué era incorrecto según el modelo de objetos
de Booch o la especificación, cómo lo detectaste (prueba sellada, mypy, traza manual) y la corrección.

| # | Grupo | Lo que propuso el LLM | Por qué era incorrecto | Cómo lo detectaste | Corrección aplicada |
|---|---|---|---|---|---|
| 1 |E03|Que en ves de un string devolviera el numero de la clave|Rompia lo ya diseñado en el diagrama|Leyendo el código y el diagrama|Ajuste el valor de retorno |
| 2 | | | | | |
| 3 | | | | | |

## 3. Deducciones propias (sin IA)

Constantes y reglas que dedujiste de los ejemplos de la especificación (ESCALA, recargos, regla de
colisión, descuentos, transiciones, tabla `lineas`): procedimiento seguido y prueba que lo confirmó.

| Elemento | Hipótesis | Ejemplos usados | Resultado de la prueba |
|---|---|---|---|
| | | | |

## 4. Declaración

Declaro que puedo explicar y modificar, sin asistencia, cada línea de este repositorio.

Nombre: ______________________  Número de control: ____________  Fecha: __________
