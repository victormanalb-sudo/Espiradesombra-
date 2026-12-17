#!/usr/bin/env python3
# Buscador de parámetros para Kilómetro
# Python 3.10+ | Solo biblioteca estándar
#
# IMPORTANTE:
# - Este programa busca combinaciones dentro de los rangos introducidos.
# - No demuestra que exista energía neta gratuita.
# - La flotabilidad se modela como fuerza útil aproximada por tramo.
# - Para un balance físico definitivo hay que incluir el agua desplazada,
#   el estado inicial/final, las masas sumergidas, rozamientos y reposición.

from dataclasses import dataclass, asdict
from itertools import product
import csv
import json
import math

G = 9.80665  # m/s²


@dataclass
class Params:
    # Geometría y masa
    rho: float                 # densidad del fluido, kg/m³
    V_obj: float               # volumen desplazado del objeto, m³
    m_obj: float               # masa del objeto sin lastre, kg
    V_lastre: float            # volumen desplazado por el lastre sumergido, m³
    m_lastre: float            # masa del lastre, kg
    H1: float                  # recorrido vertical etapa 1, m
    H3: float                  # recorrido vertical etapa 3, m
    H5: float                  # descenso etapa 5, m

    # Giro etapa 2: 1,5 vueltas
    I: float                   # momento de inercia equivalente, kg·m²
    omega_min: float           # velocidad angular mínima, rad/s
    omega_max: float           # velocidad angular máxima, rad/s
    tau_resistente: float      # par resistente medio, N·m

    # Eficiencias (0–1)
    eta_gen: float
    eta_trans: float
    eta_act4: float
    eta_act6: float

    # Consumos por evento
    E_perno4: float            # energía mecánica para perno etapa 4, J
    E_perno6: float            # energía mecánica para perno etapa 6, J
    E_control: float           # control/electrónica por ciclo, J
    E_aux: float               # otros auxiliares por ciclo, J

    # Reservas/pérdidas de diseño
    fraccion_perdidas_13: float  # fracción perdida del trabajo disponible en 1 y 3
    fraccion_perdidas_5: float   # fracción perdida en descenso, antes del generador


def calc(p: Params):
    # Modelo aproximado: objeto y lastre sumergidos durante cada tramo.
    # Empuje total = rho*g*(V_obj + V_lastre).
    V_total = p.V_obj + p.V_lastre
    m_total_sin = p.m_obj
    m_total_con = p.m_obj + p.m_lastre
    empuje_masa_equiv = p.rho * V_total

    # Condiciones de flotabilidad (sin/con lastre), sin rozamiento.
    margen_subida_sin = empuje_masa_equiv - m_total_sin  # kg equivalentes
    margen_bajada_con = m_total_con - empuje_masa_equiv  # kg equivalentes

    # Trabajo ideal por tramo. Se limita a cero si la fuerza no favorece
    # el sentido requerido; la energía necesaria se estima aparte.
    E1_ideal = max(0.0, margen_subida_sin * G * p.H1)
    E3_ideal = max(0.0, margen_subida_sin * G * p.H3)
    E5_ideal = max(0.0, margen_bajada_con * G * p.H5)

    E13_util = (E1_ideal + E3_ideal) * (1.0 - p.fraccion_perdidas_13)
    E5_mec = E5_ideal * (1.0 - p.fraccion_perdidas_5)
    E5_electrica = E5_mec * p.eta_gen * p.eta_trans

    # Etapa 2: 1,5 vueltas = 3*pi rad. Par resistente constante.
    theta2 = 3.0 * math.pi
    E2_resistente = p.tau_resistente * theta2
    E_rotor = 0.5 * p.I * max(0.0, p.omega_max**2 - p.omega_min**2)
    # La energía del rotor no se considera gratis: se muestra como reserva
    # que debe cargarse y recuperarse con eficiencia menor o igual a 1.
    E2_requerida = E2_resistente + E_rotor

    # Etapas 4 y 6: energía eléctrica de accionamiento para aportar el
    # trabajo mecánico de cada perno.
    E4_electrica = p.E_perno4 / max(p.eta_act4, 1e-12)
    E6_electrica = p.E_perno6 / max(p.eta_act6, 1e-12)
    E46_electrica = E4_electrica + E6_electrica + p.E_control

    # Dos métricas distintas: compensación parcial 1+3 vs giro;
    # salida eléctrica del descenso menos los actuadores y auxiliares.
    compensacion_13_2 = E13_util / E2_requerida if E2_requerida > 0 else math.inf
    salida_descenso_tras_consumos = E5_electrica - E46_electrica - p.E_aux

    # Indicador preliminar de ciclo, NO un balance termodinámico completo.
    # La energía potencial/estado del agua y la reposición de lastres deben
    # añadirse antes de declarar un ciclo cerrado energéticamente viable.
    balance_preliminar = E5_electrica - E2_requerida - E46_electrica - p.E_aux

    return {
        **asdict(p),
        "margen_subida_sin_lastre_kg": margen_subida_sin,
        "margen_bajada_con_lastre_kg": margen_bajada_con,
        "sube_sin_lastre": margen_subida_sin > 0,
        "baja_con_lastre": margen_bajada_con > 0,
        "E1_disponible_J": E1_ideal,
        "E3_disponible_J": E3_ideal,
        "E13_util_J": E13_util,
        "E2_giro_resistente_J": E2_resistente,
        "E2_reserva_rotor_J": E_rotor,
        "E2_requerida_J": E2_requerida,
        "E5_mecanica_J": E5_mec,
        "E5_electrica_J": E5_electrica,
        "E46_electrica_J": E46_electrica,
        "compensacion_13_sobre_2": compensacion_13_2,
        "salida_descenso_tras_consumos_J": salida_descenso_tras_consumos,
        "balance_preliminar_J": balance_preliminar,
        "candidato_mecanico": margen_subida_sin > 0 and margen_bajada_con > 0,
    }


def valores(inicio, fin, paso):
    if paso <= 0:
        raise ValueError("El paso debe ser mayor que cero.")
    n = int(round((fin - inicio) / paso))
    if fin < inicio:
        raise ValueError("El máximo debe ser >= mínimo.")
    return [round(inicio + i * paso, 10) for i in range(n + 1)]


def buscar():
    print("\nBUSCADOR DE PARÁMETROS — KILÓMETRO")
    print("Introduce rangos de búsqueda. Usa valores compatibles con tu diseño real.")
    print("El programa no presupone que el ciclo produzca energía neta positiva.\n")

    rho = float(input("Densidad del fluido [kg/m³] (agua dulce=1000): ") or "1000")

    V_obj = valores(
        float(input("V_obj mínimo [m³] (p.ej. 0.05): ") or "0.05"),
        float(input("V_obj máximo [m³] (p.ej. 0.50): ") or "0.50"),
        float(input("Paso V_obj [m³] (p.ej. 0.05): ") or "0.05"),
    )
    m_obj = valores(
        float(input("m_obj mínima [kg] (p.ej. 10): ") or "10"),
        float(input("m_obj máxima [kg] (p.ej. 100): ") or "100"),
        float(input("Paso m_obj [kg] (p.ej. 10): ") or "10"),
    )
    m_lastre = valores(
        float(input("m_lastre mínima [kg] (p.ej. 1): ") or "1"),
        float(input("m_lastre máxima [kg] (p.ej. 50): ") or "50"),
        float(input("Paso m_lastre [kg] (p.ej. 5): ") or "5"),
    )
    V_lastre = float(input("Volumen sumergido del lastre V_lastre [m³] (0 si despreciable): ") or "0")
    H = float(input("Altura total por tramo [m] (p.ej. 2): ") or "2")
    H1, H3, H5 = H / 2, H / 2, H

    I = float(input("Inercia equivalente I [kg·m²] (p.ej. 0.2): ") or "0.2")
    omega_min = float(input("omega mínima [rad/s] (p.ej. 0): ") or "0")
    omega_max = float(input("omega máxima [rad/s] (p.ej. 2): ") or "2")
    tau = float(input("Par resistente medio en etapa 2 [N·m] (p.ej. 1): ") or "1")

    eta_gen = float(input("Eficiencia generador 0–1 (p.ej. 0.8): ") or "0.8")
    eta_trans = float(input("Eficiencia transmisión 0–1 (p.ej. 0.9): ") or "0.9")
    eta4 = float(input("Eficiencia actuador perno 4, 0–1 (p.ej. 0.7): ") or "0.7")
    eta6 = float(input("Eficiencia actuador perno 6, 0–1 (p.ej. 0.7): ") or "0.7")
    E4 = float(input("Trabajo mecánico perno 4 [J] (p.ej. 2): ") or "2")
    E6 = float(input("Trabajo mecánico perno 6 [J] (p.ej. 2): ") or "2")
    E_control = float(input("Energía control por ciclo [J] (p.ej. 1): ") or "1")
    E_aux = float(input("Otros auxiliares por ciclo [J] (p.ej. 0): ") or "0")
    loss13 = float(input("Fracción pérdidas etapas 1+3, 0–1 (p.ej. 0.1): ") or "0.1")
    loss5 = float(input("Fracción pérdidas descenso antes del generador, 0–1 (p.ej. 0.1): ") or "0.1")

    for name, x in [
        ("eta_gen", eta_gen), ("eta_trans", eta_trans), ("eta4", eta4),
        ("eta6", eta6), ("loss13", loss13), ("loss5", loss5)
    ]:
        if not 0 <= x <= 1:
            raise ValueError(f"{name} debe estar entre 0 y 1.")
    if rho <= 0 or min(H1, H3, H5, I, omega_min, omega_max) < 0:
        raise ValueError("Densidad positiva y magnitudes no negativas requeridas.")
    if omega_max < omega_min:
        raise ValueError("omega máxima debe ser >= omega mínima.")

    results = []
    for vo, mo, ml in product(V_obj, m_obj, m_lastre):
        p = Params(
            rho=rho, V_obj=vo, m_obj=mo, V_lastre=V_lastre, m_lastre=ml,
            H1=H1, H3=H3, H5=H5, I=I,
            omega_min=omega_min, omega_max=omega_max,
            tau_resistente=tau, eta_gen=eta_gen, eta_trans=eta_trans,
            eta_act4=eta4, eta_act6=eta6, E_perno4=E4, E_perno6=E6,
            E_control=E_control, E_aux=E_aux,
            fraccion_perdidas_13=loss13, fraccion_perdidas_5=loss5,
        )
        r = calc(p)
        # Filtro básico: sube sin lastre y baja con lastre.
        if r["candidato_mecanico"]:
            results.append(r)

    results.sort(key=lambda r: r["balance_preliminar_J"], reverse=True)
    print(f"\nCombinaciones mecánicamente candidatas: {len(results)}")
    if not results:
        print("No se encontró ninguna combinación en los rangos indicados.")
        print("Prueba otros rangos, revisa volumen sumergido o cambia la geometría.")
        return

    print("\nMejores 10 por balance preliminar (no es prueba de ciclo cerrado):")
    for i, r in enumerate(results[:10], 1):
        print(
            f"{i:2d}) V_obj={r['V_obj']:.4g} m³, m_obj={r['m_obj']:.4g} kg, "
            f"m_lastre={r['m_lastre']:.4g} kg | "
            f"E5 eléctrica={r['E5_electrica_J']:.2f} J | "
            f"E2={r['E2_requerida_J']:.2f} J | "
            f"E46={r['E46_electrica_J']:.2f} J | "
            f"balance preliminar={r['balance_preliminar_J']:.2f} J"
        )

    with open("kilometro_resultados.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)
    with open("kilometro_resultados.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print("\nArchivos creados:")
    print(" - kilometro_resultados.csv")
    print(" - kilometro_resultados.json")
    print("\nAdvertencia física:")
    print("El balance mostrado es preliminar. Para validar el ciclo hay que contabilizar")
    print("el trabajo de reposición del lastre, el agua desplazada, el cambio de energía")
    print("potencial del sistema completo y cualquier fuente externa de energía.")


if __name__ == "__main__":
    buscar()
