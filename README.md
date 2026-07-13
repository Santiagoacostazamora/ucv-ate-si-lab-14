# Sistema Difuso para Evaluación de Prioridad de Beca

## Descripción
Proyecto académico que implementa un sistema de inferencia difusa para estimar la prioridad de beca de estudiantes. El modelo combina desempeño académico, asistencia, participación y situación económica para producir un puntaje continuo entre 0 y 100 y una categoría lingüística de prioridad.

## Objetivo del laboratorio
Diseñar, probar y analizar un sistema difuso capaz de representar decisiones graduales, comparar sus resultados con una regla rígida y extender el modelo original mediante el Reto MIT sin eliminar reglas ni romper la compatibilidad existente.

## Tecnologías utilizadas
- Python 3.11
- NumPy
- scikit-fuzzy
- Pandas
- Matplotlib
- pytest y coverage
- GitHub Actions
- SonarCloud

## Arquitectura del sistema difuso
El proyecto conserva una arquitectura modular:

1. `src/membership.py`: universos, variables lingüísticas y funciones de pertenencia.
2. `src/rules.py`: base de conocimiento con reglas IF-THEN.
3. `src/system.py`: construcción del `ControlSystem`.
4. `src/evaluation.py`: simulación, defuzzificación, categorización y regla rígida.
5. `src/dataset.py`: datos de estudiantes.
6. `src/main.py`: evaluación, comparación, sensibilidad y gráficos.
7. `tests/test_system.py`: pruebas unitarias y de compatibilidad.

## Variables lingüísticas
| Variable | Escala | Conjuntos |
|---|---:|---|
| Promedio | 0-20 | bajo, medio, alto |
| Asistencia | 0-100 | baja, media, alta |
| Participación | 0-10 | baja, media, alta |
| Situación económica | 0-10 | baja, media, alta |
| Prioridad de beca | 0-100 | baja, media, alta |

En la escala económica, un valor bajo representa mayor necesidad económica y un valor alto representa una situación más favorable.

## Funciones de pertenencia
Se emplean funciones trapezoidales en los extremos y triangulares en la zona media. Esta combinación mantiene transiciones suaves y permite que un mismo valor pertenezca parcialmente a dos conjuntos adyacentes.

- Promedio: bajo `[0, 0, 10, 13]`, medio `[11, 14, 17]`, alto `[15, 18, 20, 20]`.
- Asistencia: baja `[0, 0, 50, 65]`, media `[55, 75, 90]`, alta `[80, 90, 100, 100]`.
- Participación: baja `[0, 0, 3, 5]`, media `[4, 6, 8]`, alta `[7, 9, 10, 10]`.
- Situación económica: baja `[0, 0, 3, 5]`, media `[4, 6, 8]`, alta `[7, 9, 10, 10]`.
- Prioridad: baja `[0, 0, 30, 45]`, media `[35, 55, 75]`, alta `[65, 80, 100, 100]`.

## Reglas difusas implementadas
El sistema contiene 14 reglas: diez originales y cuatro del Reto MIT.

### Reglas originales
1. Promedio alto y asistencia alta → prioridad alta.
2. Promedio alto y participación alta → prioridad alta.
3. Promedio medio y asistencia alta → prioridad media.
4. Promedio medio y participación media → prioridad media.
5. Promedio bajo y asistencia baja → prioridad baja.
6. Promedio bajo y participación baja → prioridad baja.
7. Asistencia media y participación alta → prioridad media.
8. Promedio alto, asistencia media y participación media → prioridad alta.
9. Promedio medio, asistencia media y participación baja → prioridad media.
10. Promedio bajo, asistencia alta y participación alta → prioridad media.

### Reglas del Reto MIT
11. Promedio alto y situación económica baja → prioridad alta.
12. Promedio medio y situación económica baja → prioridad media.
13. Asistencia alta y situación económica baja → prioridad alta.
14. Promedio bajo y situación económica alta → prioridad baja.

## Proceso de inferencia
El sistema usa inferencia tipo Mamdani mediante `scikit-fuzzy`:

1. Fuzzificación de las entradas numéricas.
2. Evaluación de antecedentes con operadores difusos.
3. Activación y agregación de consecuentes.
4. Defuzzificación de la salida `prioridad_beca`.
5. Categorización: baja si el puntaje es menor que 40, media entre 40 y 69.99, y alta desde 70.

## Análisis de sensibilidad
`src/main.py` varía el promedio de 0 a 20 manteniendo asistencia 85, participación 7 y situación económica 5. El gráfico `grafico_sensibilidad.png` permite observar zonas sin activación, transiciones graduales y cambios de categoría.

## Comparación con regla rígida
La regla rígida concede alta prioridad únicamente cuando:

```text
promedio >= 16 AND asistencia >= 80 AND participación >= 7
```

A diferencia de esa decisión binaria, el sistema difuso genera puntajes intermedios. En la muestra, el Estudiante 3 recibe prioridad media con 55.00 aunque la regla rígida solo lo clasifica como “No alta prioridad”.

## Implementación del Reto MIT
La extensión añade `situacion_economica` como antecedente de 0 a 10, conserva todas las reglas anteriores y permite construir dos versiones del sistema:

```python
build_system(include_economic_variable=False)  # sistema original
build_system(include_economic_variable=True)   # sistema extendido
```

La evaluación sigue aceptando llamadas con tres entradas. Cuando la variable económica no se proporciona, se usa 5.0 como valor neutro para mantener compatibilidad.

## Cambios realizados respecto al sistema original
- Incorporación de la variable y sus tres conjuntos difusos.
- Adición de cuatro reglas económicas sin eliminar las diez reglas originales.
- Extensión del dataset y de la función de evaluación.
- Comparación reproducible antes/después.
- Gráfico específico de situación económica.
- Eliminación del dataset duplicado en `evaluation.py`.
- Protección de `main.py` con `if __name__ == '__main__'`.
- Ampliación de las pruebas del Reto MIT.
- Restauración y actualización de la documentación y los gráficos.

## Resultados obtenidos
| Estudiante | Promedio | Asistencia | Participación | Situación económica | Prioridad | Categoría |
|---|---:|---:|---:|---:|---:|---|
| Estudiante 1 | 19 | 95 | 9 | 2 | 85.91 | Alta prioridad |
| Estudiante 2 | 16 | 85 | 7 | 4 | 72.26 | Alta prioridad |
| Estudiante 3 | 13 | 78 | 6 | 5 | 55.00 | Prioridad media |
| Estudiante 4 | 11 | 60 | 4 | 7 | 20.68 | Baja prioridad |
| Estudiante 5 | 9 | 45 | 2 | 9 | 19.00 | Baja prioridad |

En la comparación histórica, el Estudiante 2 aumenta de 69.14 a 72.26. Los demás casos mantienen su puntaje porque las nuevas reglas no modifican la agregación con fuerza suficiente.

## Instalación
### Windows
```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux/macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Cómo ejecutar el proyecto
```bash
python src/main.py
```

## Estructura de carpetas
```text
Tarea14/
├── .github/workflows/build.yml
├── src/
│   ├── __init__.py
│   ├── dataset.py
│   ├── evaluation.py
│   ├── main.py
│   ├── membership.py
│   ├── rules.py
│   └── system.py
├── tests/
│   ├── __init__.py
│   └── test_system.py
├── conftest.py
├── informe_reto_mit.md
├── requirements.txt
├── sonar-project.properties
└── README.md
```

## Capturas sugeridas
- `grafico_promedio.png`
- `grafico_asistencia.png`
- `grafico_participacion.png`
- `grafico_situacion_economica.png`
- `grafico_prioridad.png`
- `grafico_sensibilidad.png`
- Consola con la tabla de cinco estudiantes.
- Consola con la comparación antes/después.

## Pruebas unitarias
```bash
pytest tests/ -v
```

La suite verifica variables, universos, reglas, evaluación, sensibilidad, regla rígida, dataset, compatibilidad y comportamiento de la situación económica.

## Cobertura
```bash
coverage run -m pytest tests/ -v
coverage report -m
coverage xml
```

El archivo `coverage.xml` es consumido por SonarCloud. `src/main.py` está excluido de la métrica porque contiene la orquestación y generación de gráficos.

## GitHub Actions
El workflow `.github/workflows/build.yml` se ejecuta en pushes a `main` y `develop`, y en pull requests. Instala dependencias, ejecuta pruebas con cobertura y lanza el análisis de SonarCloud.

## SonarCloud
`sonar-project.properties` define las carpetas de código y pruebas, la versión de Python y la ruta del reporte de cobertura. El pipeline requiere el secreto `SONAR_TOKEN` configurado en GitHub.

## Conclusiones
La extensión económica mejora la contextualización del modelo sin sustituir el mérito académico ni alterar indiscriminadamente los resultados. En la muestra real, solo un caso cambia de categoría, lo que demuestra una influencia acotada y explicable. El sistema sigue siendo un apoyo a la decisión y no un mecanismo autónomo de asignación.

## Trabajo futuro
- Validar funciones y reglas con especialistas en becas y trabajo social.
- Incorporar ingresos per cápita, número de dependientes y vulnerabilidad documentada.
- Analizar sensibilidad específica de la variable económica.
- Agregar trazabilidad de reglas activadas por estudiante.
- Probar el modelo con datos anonimizados y métricas de equidad entre grupos.
