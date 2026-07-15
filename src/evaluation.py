"""
evaluation.py
Funciones reutilizables para evaluar estudiantes y comparar el sistema difuso
con una regla rígida tradicional.
"""

from skfuzzy import control as ctrl

from src.dataset import ESTUDIANTES


def _category_from_score(score):
    """Convierte el puntaje numérico de prioridad en una categoría lingüística."""
    if score < 40:
        return 'Baja prioridad'
    if score < 70:
        return 'Prioridad media'
    return 'Alta prioridad'


def evaluate_student(scholarship_control, promedio_value, asistencia_value,
                     participacion_value, situacion_economica_value=None):
    """
    Evalúa a un estudiante mediante un ``ControlSystem`` ya construido.

    ``situacion_economica_value`` es opcional para conservar compatibilidad con
    el sistema original. Cuando se usa el sistema extendido y no se proporciona
    el dato, se adopta el valor neutro 5.0.
    """
    simulator = ctrl.ControlSystemSimulation(scholarship_control)
    simulator.input['promedio'] = promedio_value
    simulator.input['asistencia'] = asistencia_value
    simulator.input['participacion'] = participacion_value

    economic_value = 5.0 if situacion_economica_value is None else situacion_economica_value
    antecedent_labels = {antecedent.label for antecedent in scholarship_control.antecedents}
    if 'situacion_economica' in antecedent_labels:
        simulator.input['situacion_economica'] = economic_value

    simulator.compute()
    score = float(simulator.output.get('prioridad_beca', 0.0))

    return {
        'promedio': promedio_value,
        'asistencia': asistencia_value,
        'participacion': participacion_value,
        'situacion_economica': economic_value,
        'prioridad_score': round(score, 2),
        'categoria': _category_from_score(score),
    }


def rigid_rule(promedio_value, asistencia_value, participacion_value):
    """
    Regla rígida usada como referencia:
    promedio >= 16, asistencia >= 80 y participación >= 7.
    """
    if promedio_value >= 16 and asistencia_value >= 80 and participacion_value >= 7:
        return 'Alta prioridad'
    return 'No alta prioridad'
