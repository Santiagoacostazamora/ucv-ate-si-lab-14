# Informe del laboratorio: Sistema Difuso para Evaluación de Prioridad de Beca

## 1. Auditoría del proyecto

### 1.1 Estructura y módulos existentes
El proyecto conserva una estructura modular en `src/`, una suite de pruebas en `tests/`, configuración de integración continua en `.github/workflows/`, dependencias en `requirements.txt` y análisis estático mediante `sonar-project.properties`.

- `membership.py`: define universos, variables lingüísticas y funciones de pertenencia.
- `rules.py`: contiene la base de conocimiento difusa.
- `system.py`: construye el sistema de control.
- `evaluation.py`: ejecuta simulaciones, clasifica la salida y aplica la regla rígida.
- `dataset.py`: centraliza los estudiantes de prueba.
- `main.py`: genera evaluaciones, comparaciones, sensibilidad y gráficos.
- `test_system.py`: valida variables, reglas, evaluación, dataset y compatibilidad.

### 1.2 Flujo del programa
El programa crea las variables, construye las reglas, instancia el `ControlSystem`, carga las entradas de cada estudiante, fuzzifica los valores, evalúa y agrega las reglas, defuzzifica la prioridad y finalmente asigna una categoría. Después ejecuta la comparación con la regla rígida, el análisis de sensibilidad y la comparación antes/después.

### 1.3 Estado encontrado antes de completar el trabajo
La versión recibida ya contenía gran parte del Reto MIT: la variable económica, sus funciones de pertenencia, cuatro reglas nuevas, datos económicos y una comparación inicial. Sin embargo, la documentación y los gráficos rastreados estaban eliminados del árbol de trabajo, faltaba el gráfico económico, existía un dataset duplicado en `evaluation.py`, `main.py` ejecutaba todo al importarse y las pruebas no cubrían expresamente la nueva variable.

### 1.4 Partes implementadas previamente
- Tres entradas originales: promedio, asistencia y participación.
- Salida prioridad de beca.
- Funciones triangulares y trapezoidales.
- Diez reglas difusas originales.
- Inferencia Mamdani y defuzzificación.
- Evaluación de estudiantes.
- Regla rígida de comparación.
- Análisis de sensibilidad del promedio.
- Pruebas unitarias base.
- Implementación parcial de situación económica y cuatro reglas MIT.

### 1.5 Partes completadas
- Compatibilidad explícita entre sistema original y extendido.
- Evaluación de cinco estudiantes con resultados reproducibles.
- Explicaciones basadas en la variación real del puntaje.
- Gráfico de funciones de pertenencia de situación económica.
- Pruebas específicas del Reto MIT.
- Eliminación del dataset duplicado.
- Ejecución segura de `main.py` mediante función `run()`.
- Restauración y actualización de README, informe y gráficos.

## 2. Implementación del Reto MIT

Se incorporó `situacion_economica` como antecedente con universo de 0 a 10. En esta escala, los valores bajos indican mayor necesidad económica y los altos una situación más favorable.

- Baja: función trapezoidal `[0, 0, 3, 5]`.
- Media: función triangular `[4, 6, 8]`.
- Alta: función trapezoidal `[7, 9, 10, 10]`.

Se conservaron las diez reglas originales y se añadieron:

1. Promedio alto y situación económica baja → prioridad alta.
2. Promedio medio y situación económica baja → prioridad media.
3. Asistencia alta y situación económica baja → prioridad alta.
4. Promedio bajo y situación económica alta → prioridad baja.

La función `build_system(include_economic_variable=False)` reproduce el modelo anterior, mientras que el valor `True` activa la extensión. La función de evaluación mantiene la firma original y usa 5.0 como valor económico neutro cuando no se proporciona una cuarta entrada.

## 3. Evaluación de cinco estudiantes

| Estudiante | Promedio | Asistencia | Participación | Situación económica | Prioridad obtenida | Categoría |
|---|---:|---:|---:|---:|---:|---|
| Estudiante 1 | 19 | 95 | 9 | 2 | 85.91 | Alta prioridad |
| Estudiante 2 | 16 | 85 | 7 | 4 | 72.26 | Alta prioridad |
| Estudiante 3 | 13 | 78 | 6 | 5 | 55.00 | Prioridad media |
| Estudiante 4 | 11 | 60 | 4 | 7 | 20.68 | Baja prioridad |
| Estudiante 5 | 9 | 45 | 2 | 9 | 19.00 | Baja prioridad |

## 4. Comparación antes y después del Reto MIT

| Estudiante | Prioridad anterior | Prioridad nueva | Explicación del cambio |
|---|---:|---:|---|
| Estudiante 1 | 85.91 | 85.91 | Las reglas académicas ya producían una prioridad alta; la nueva variable no cambió la agregación final. |
| Estudiante 2 | 69.14 | 72.26 | La necesidad económica activó reglas de apoyo y elevó el resultado hasta prioridad alta. |
| Estudiante 3 | 55.00 | 55.00 | El valor económico medio no activó reglas nuevas con fuerza suficiente para modificar la salida. |
| Estudiante 4 | 20.68 | 20.68 | La regla económica de prioridad baja fue coherente con la salida ya dominante y no alteró el centroide. |
| Estudiante 5 | 19.00 | 19.00 | Las reglas originales ya determinaban una prioridad baja; la condición económica alta reforzó sin desplazar el puntaje. |

## 5. Justificación técnica y ética

El sistema puede considerarse más justo en el sentido de equidad contextual, porque ya no evalúa únicamente resultados académicos y conductuales, sino también la necesidad material. El cambio del Estudiante 2 demuestra que un caso ubicado cerca del límite puede recibir una corrección razonable cuando existe vulnerabilidad económica.

La principal ventaja es que la lógica difusa permite incorporar la situación económica de manera gradual, evitando un bono fijo o un umbral abrupto. También mantiene el mérito académico porque las nuevas reglas combinan la necesidad con promedio o asistencia. Entre los riesgos están la mala interpretación de la escala, datos económicos inexactos, fraude, invasión de privacidad y sesgos derivados de funciones de pertenencia diseñadas sin validación empírica.

El impacto social potencial es positivo si el modelo ayuda a identificar estudiantes capaces que enfrentan barreras económicas. Sin embargo, no debe convertirse en una decisión automática. Técnicamente, las reglas y funciones deben ser revisadas por especialistas, auditadas periódicamente y acompañadas de explicaciones y mecanismos de apelación.

## 6. Respuestas del cuestionario

### 1. ¿Qué diferencia existe entre lógica clásica y lógica difusa?
La lógica clásica trabaja con estados binarios: una condición es verdadera o falsa. Por ejemplo, una regla rígida puede afirmar que un promedio de 16 cumple el requisito y uno de 15.99 no lo cumple, aunque la diferencia sea mínima. La lógica difusa admite grados de verdad entre 0 y 1, por lo que representa transiciones graduales. En este laboratorio, un promedio puede ser parcialmente medio y parcialmente alto, lo que produce decisiones menos abruptas y más próximas a la forma en que se evalúan situaciones humanas.

### 2. ¿Qué es un grado de pertenencia?
Es un valor numérico entre 0 y 1 que expresa cuánto pertenece una entrada a un conjunto difuso. Un grado 0 significa ausencia de pertenencia, un grado 1 pertenencia completa y los valores intermedios indican pertenencia parcial. No representa una probabilidad, sino la intensidad con la que el valor satisface una etiqueta lingüística, como “promedio medio” o “asistencia alta”.

### 3. ¿Por qué un estudiante puede pertenecer parcialmente a dos conjuntos al mismo tiempo?
Porque las funciones de pertenencia se superponen. Esa superposición evita fronteras artificiales y permite representar casos intermedios. Por ejemplo, un promedio cercano a 16 puede presentar cierto grado de pertenencia a “medio” y también a “alto”. Las reglas asociadas a ambos conjuntos pueden activarse simultáneamente y sus efectos se combinan en la salida final.

### 4. ¿Qué representa el proceso de fuzzificación?
La fuzzificación convierte cada valor numérico de entrada en grados de pertenencia. Cuando el sistema recibe promedio, asistencia, participación y situación económica, calcula en qué medida cada dato pertenece a sus etiquetas baja, media o alta. Este paso traduce datos exactos al lenguaje utilizado por las reglas difusas.

### 5. ¿Qué representa el proceso de defuzzificación?
La defuzzificación transforma la salida difusa agregada en un único valor numérico. Después de que varias reglas generan recomendaciones parciales de prioridad baja, media o alta, el sistema calcula un centroide sobre la superficie resultante. El puntaje obtenido entre 0 y 100 permite comparar estudiantes y asignar una categoría comprensible.

### 6. ¿Qué regla difusa considera más importante dentro del laboratorio?
Una de las reglas más importantes es “promedio alto y situación económica baja → prioridad alta”. Su relevancia proviene de que integra mérito y necesidad, dos dimensiones centrales en la asignación de becas. No concede prioridad únicamente por vulnerabilidad ni únicamente por rendimiento; exige una combinación que puede interpretarse y justificarse. La regla de asistencia alta y situación económica baja también es significativa porque reconoce constancia académica incluso cuando el promedio no es el único indicador favorable.

### 7. ¿Qué diferencia encontró entre la lógica difusa y la regla rígida según los resultados?
La regla rígida solo distingue entre “Alta prioridad” y “No alta prioridad” mediante tres umbrales. El sistema difuso entrega un puntaje y tres categorías, por lo que conserva información sobre casos intermedios. El Estudiante 3 obtuvo 55.00 y prioridad media, mientras la regla rígida lo agrupó simplemente como “No alta prioridad”. Además, el Estudiante 2 pasó de 69.14 a 72.26 al considerar su situación económica, un cambio gradual que una regla binaria no podría representar adecuadamente.

### 8. ¿Qué riesgos tendría utilizar este sistema para asignar becas reales?
El principal riesgo es convertir un modelo académico en una decisión automática sin validación institucional. Las funciones de pertenencia pueden contener criterios subjetivos; los datos económicos pueden estar incompletos o desactualizados; y las reglas pueden favorecer o perjudicar de manera no prevista a determinados grupos. También existen riesgos de privacidad, manipulación de información y falta de transparencia. Por ello, el sistema debería funcionar como apoyo, registrar las reglas activadas, permitir revisión humana y ofrecer un mecanismo de apelación.

### 9. ¿Qué variables adicionales podrían incorporarse?
Podrían incorporarse ingresos familiares per cápita, número de dependientes, situación laboral de los responsables, gastos médicos, discapacidad, distancia al centro educativo, calidad de conectividad, condición de desplazamiento, rendimiento histórico y riesgo de abandono. La inclusión de nuevas variables debe limitarse a datos relevantes, verificables y proporcionalmente necesarios para evitar invasiones de privacidad o discriminación indirecta.

### 10. ¿En qué otros contextos podría aplicarse un sistema difuso similar?
Un sistema semejante puede utilizarse en priorización de atención médica, evaluación de riesgo crediticio, selección de beneficiarios de programas sociales, mantenimiento preventivo, control de calidad, clasificación de proveedores, apoyo a admisiones académicas y gestión de inventarios. Es especialmente útil cuando las decisiones dependen de varios criterios graduales y no existe una frontera objetiva entre categorías.

## 7. Conclusión
El proyecto final conserva las diez reglas originales y añade cuatro reglas económicas sin romper la interfaz previa.  
La muestra de cinco estudiantes produjo puntajes entre 19.00 y 85.91.  
Solo el Estudiante 2 cambió de 69.14 a 72.26 y alcanzó prioridad alta.  
Los demás resultados se mantuvieron, evidenciando una influencia económica selectiva.  
La lógica difusa distinguió casos medios que la regla rígida agrupó como no prioritarios.  
La nueva variable mejora la equidad contextual, pero no sustituye la revisión humana.  
La suite final valida variables, reglas, compatibilidad, sensibilidad y datos económicos.  
El sistema queda modular, documentado y preparado para análisis continuo.
