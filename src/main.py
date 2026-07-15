"""
Punto de entrada del sistema difuso de evaluación de prioridad de beca.
Genera tablas comparativas, gráficos y análisis de sensibilidad.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

from src.dataset import ESTUDIANTES
from src.evaluation import evaluate_student, rigid_rule
from src.membership import create_variables
from src.system import build_system


def plot_membership(variable, title, filename):
    """Guarda el gráfico de las funciones de pertenencia de una variable."""
    plt.figure(figsize=(8, 4))
    for term_name, term in variable.terms.items():
        plt.plot(variable.universe, term.mf, label=term_name)
    plt.title(title)
    plt.xlabel('Universo de discurso')
    plt.ylabel('Grado de pertenencia')
    plt.ylim(-0.05, 1.05)
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
    print(f"Gráfico guardado: {filename}")


def explain_change(before_score, after_score, economic_value):
    """Explica la variación observada entre el sistema base y el extendido."""
    difference = after_score - before_score
    if abs(difference) < 0.01:
        return 'La nueva variable no activó reglas con fuerza suficiente para alterar el resultado.'
    if difference > 0 and economic_value <= 5:
        return 'La necesidad económica activó reglas de apoyo y elevó la prioridad.'
    if difference < 0 and economic_value >= 7:
        return 'La situación económica alta reforzó una salida de prioridad baja.'
    if difference > 0:
        return 'La interacción de la nueva variable con las reglas existentes elevó la prioridad.'
    return 'La interacción de la nueva variable con las reglas existentes redujo la prioridad.'


def build_assessment_table(control, students):
    """Evalúa una colección de estudiantes y devuelve una tabla lista para mostrar."""
    rows = []
    for student in students:
        result = evaluate_student(
            control,
            student['promedio'],
            student['asistencia'],
            student['participacion'],
            student['situacion_economica'],
        )
        result['estudiante'] = student['nombre']
        rows.append(result)
    return pd.DataFrame(rows)[[
        'estudiante', 'promedio', 'asistencia', 'participacion',
        'situacion_economica', 'prioridad_score', 'categoria',
    ]]


def build_comparison_table(legacy_control, extended_control, students):
    """Compara los puntajes antes y después de incorporar situación económica."""
    rows = []
    for student in students:
        before = evaluate_student(
            legacy_control,
            student['promedio'],
            student['asistencia'],
            student['participacion'],
        )
        after = evaluate_student(
            extended_control,
            student['promedio'],
            student['asistencia'],
            student['participacion'],
            student['situacion_economica'],
        )
        rows.append({
            'estudiante': student['nombre'],
            'prioridad_anterior': before['prioridad_score'],
            'prioridad_nueva': after['prioridad_score'],
            'explicacion': explain_change(
                before['prioridad_score'],
                after['prioridad_score'],
                student['situacion_economica'],
            ),
        })
    return pd.DataFrame(rows)


def run():
    """Ejecuta el laboratorio completo sin efectos secundarios al importar el módulo."""
    scholarship_control = build_system(include_economic_variable=True)
    legacy_control = build_system(include_economic_variable=False)

    result = evaluate_student(scholarship_control, 16, 85, 7, 5)
    print(f"Prioridad de beca sugerida: {result['prioridad_score']:.2f}/100")

    variables = create_variables()
    plot_membership(variables.promedio, 'Promedio académico', 'grafico_promedio.png')
    plot_membership(variables.asistencia, 'Asistencia', 'grafico_asistencia.png')
    plot_membership(variables.participacion, 'Participación', 'grafico_participacion.png')
    plot_membership(
        variables.situacion_economica,
        'Situación económica',
        'grafico_situacion_economica.png',
    )
    plot_membership(variables.prioridad_beca, 'Prioridad de beca', 'grafico_prioridad.png')

    student_sample = ESTUDIANTES[:5]
    assessment_df = build_assessment_table(scholarship_control, student_sample)
    print("\nEvaluación de cinco estudiantes:")
    print(assessment_df.to_string(index=False))

    sensitivity_rows = [
        evaluate_student(scholarship_control, average, 85, 7, 5)
        for average in range(0, 21)
    ]
    sensitivity_df = pd.DataFrame(sensitivity_rows)
    plt.figure(figsize=(9, 5))
    plt.plot(sensitivity_df['promedio'], sensitivity_df['prioridad_score'], marker='o')
    plt.title('Análisis de sensibilidad: promedio vs prioridad de beca')
    plt.xlabel('Promedio académico')
    plt.ylabel('Prioridad de beca')
    plt.ylim(0, 100)
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('grafico_sensibilidad.png')
    plt.close()
    print("\nGráfico de sensibilidad guardado: grafico_sensibilidad.png")

    comparison_df = build_comparison_table(
        legacy_control,
        scholarship_control,
        student_sample,
    )
    print("\nComparación antes y después del reto MIT:")
    print(comparison_df.to_string(index=False))

    print("\nComparación: Sistema Difuso vs Regla Rígida")
    print('-' * 70)
    print(f"{'Estudiante':<14} {'Difuso':<22} {'Rígida':<20}")
    print('-' * 70)
    for row in assessment_df.to_dict('records'):
        rigid_result = rigid_rule(row['promedio'], row['asistencia'], row['participacion'])
        print(f"{row['estudiante']:<14} {row['categoria']:<22} {rigid_result:<20}")


if __name__ == '__main__':
    run()
