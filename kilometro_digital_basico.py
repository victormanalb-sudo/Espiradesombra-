#!/usr/bin/env python3
"""
KILÓMETRO — gemelo digital básico v0.1
=====================================

Modelo exploratorio, NO validación de rendimiento ni diseño constructivo.

Qué representa:
- Recorrido recto que gira alrededor de un eje.
- Escudo circular solidario con el recorrido.
- Objeto móvil cuya flotabilidad efectiva cambia al transferirle un lastre.
- Seis etapas lógicas y una rotación de 540° en la etapa 3.
- Contabilidad separada de energía potencial, generador, actuador, pernos y arrastre.

Límites importantes:
- La inversión del objeto en etapa 3 se representa como evento de la secuencia,
  no se deduce todavía de una geometría de bielas/guías que no está especificada.
- El arrastre del escudo se aproxima con área efectiva expuesta y coeficiente ajustables;
  no se afirma que el escudo reduzca la resistencia sin medición.
- No hay energía gratis: los balances son diagnósticos y el ciclo aún no cierra
  automáticamente la posición/energía de todos los componentes.
- Las dimensiones por defecto son parámetros ilustrativos editables.

Uso:
    python kilometro_digital_basico.py
    python kilometro_digital_basico.py --diametro 3 --longitud 2 --lastre 10
"""

from __future__ import annotations
import argparse
import json
import math
from dataclasses import asdict, dataclass
from pathlib import Path

G = 9.81
RHO_WATER = 1000.0


@dataclass
class Params:
    # Geometría: valores ilustrativos, no dimensiones confirmadas del diseño.
    track_length_m: float = 2.0
    shield_diameter_m: float = 3.0
    shield_effective_area_m2: float = 0.05  # área efectiva expuesta al agua, NO el área del círculo
    shield_drag_coefficient: float = 0.15  # parámetro efectivo, por calibrar
    shield_mass_kg: float = 8.0  # masa supuesta del escudo/anillo, editable
    track_mass_kg: float = 80.0
    track_other_inertia_kgm2: float = 8.0

    # Objeto y lastre.
    object_mass_kg: float = 12.0
    object_displaced_volume_m3: float = 0.020
    ballast_mass_kg: float = 10.0
    ballast_displaced_volume_m3: float = 0.0005
    object_speed_m_s: float = 0.15
    rotation_speed_rad_s: float = 0.35

    # Pérdidas/eficiencias. Deben medirse en un prototipo.
    eta_generator: float = 0.80
    eta_motor: float = 0.80
    eta_latch: float = 0.70
    latch_energy_j: float = 1.5
    water_drag_coefficient_object: float = 0.8

    # Recorrido vertical útil de la etapa lineal.
    vertical_drop_m: float = 1.0
    steps_per_stage: int = 100


def clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def object_buoyancy_margin_n(p: Params, ballast_attached: bool) -> float:
    """Positivo = fuerza ascendente neta; negativo = tendencia descendente."""
    mass = p.object_mass_kg + (p.ballast_mass_kg if ballast_attached else 0.0)
    displaced = p.object_displaced_volume_m3 + (
        p.ballast_displaced_volume_m3 if ballast_attached else 0.0
    )
    return RHO_WATER * G * displaced - mass * G


def shield_inertia_kgm2(p: Params) -> float:
    """Inercia aproximada de un anillo fino girando alrededor de un diámetro: I ≈ m R²/2.
    No representa un disco macizo; la masa real debe sustituir este parámetro.
    """
    radius = p.shield_diameter_m / 2.0
    return p.shield_mass_kg * radius * radius / 2.0


def shield_drag_torque_nm(p: Params, omega: float) -> float:
    """Par hidrodinámico con área efectiva expuesta al agua, no con el área del círculo.
    El área efectiva permite representar un escudo/anillo que acompaña al recorrido.
    Debe calibrarse en tanque; no se presupone que sea cero.
    """
    radius = p.shield_diameter_m / 2.0
    magnitude = 0.5 * RHO_WATER * p.shield_drag_coefficient * p.shield_effective_area_m2 * radius * omega**2
    return -math.copysign(magnitude, omega) if omega else 0.0


def object_drag_force_n(p: Params, speed: float) -> float:
    """Arrastre aproximado: 0.5 rho Cd A v². Área frontal asumida a partir del volumen."""
    area = max(p.object_displaced_volume_m3, 1e-6) ** (2.0 / 3.0)
    magnitude = 0.5 * RHO_WATER * p.water_drag_coefficient_object * area * speed**2
    return -math.copysign(magnitude, speed) if speed else 0.0


def simulate(p: Params) -> dict:
    if p.track_length_m <= 0 or p.shield_diameter_m <= 0:
        raise ValueError("Longitud y diámetro deben ser positivos.")
    if p.object_displaced_volume_m3 <= 0 or p.ballast_mass_kg < 0:
        raise ValueError("Volumen del objeto debe ser positivo y la masa del lastre no negativa.")
    if not 0 < p.eta_generator <= 1 or not 0 < p.eta_motor <= 1:
        raise ValueError("Las eficiencias deben estar entre 0 y 1.")

    theta = 0.0
    s = 0.0
    direction = +1
    ballast_on_object = False
    ballast_on_track = True
    energy = {
        "generator_out_j": 0.0,
        "rotation_motor_in_j": 0.0,
        "latch_electrical_in_j": 0.0,
        "object_drag_loss_j": 0.0,
        "shield_drag_loss_j": 0.0,
        "gravity_potential_change_j": 0.0,
        "object_buoyancy_work_estimate_j": 0.0,
    }
    stages = []

    def log_stage(num, name, notes):
        stages.append({
            "stage": num, "name": name, "theta_deg": round(math.degrees(theta), 2),
            "object_position_m": round(s, 4), "direction": direction,
            "ballast_on_object": ballast_on_object,
            "ballast_on_track": ballast_on_track,
            "buoyancy_margin_N": round(object_buoyancy_margin_n(p, ballast_on_object), 3),
            "notes": notes
        })

    # 1. Ascenso inicial de media longitud: el modelo estima el trabajo de flotación
    # solo como fuerza neta x desplazamiento; no se trata como electricidad generada.
    log_stage(1, "Subida inicial", "Objeto sin lastre; se estima la fuerza neta de flotación.")
    b0 = object_buoyancy_margin_n(p, False)
    ds = p.track_length_m / 2
    energy["object_buoyancy_work_estimate_j"] += b0 * ds
    s = clamp(s + ds, 0.0, p.track_length_m)

    # 2. Preparación de giro: se computa el arrastre a velocidad angular nominal.
    log_stage(2, "Preparación del giro", "El recorrido y el escudo giran solidariamente.")
    tau_drag = shield_drag_torque_nm(p, p.rotation_speed_rad_s)
    energy["shield_drag_loss_j"] += abs(tau_drag * p.rotation_speed_rad_s) * (0.25 / max(p.rotation_speed_rad_s, 1e-9))

    # 3. Giro de 540° y cambio lógico de sentido del objeto.
    # Importante: el cambio de sentido es un evento asumido hasta definir el enlace geométrico.
    theta += math.radians(540.0)
    rotation_time = abs(math.radians(540.0) / max(abs(p.rotation_speed_rad_s), 1e-9))
    tau_drag = shield_drag_torque_nm(p, p.rotation_speed_rad_s)
    energy["shield_drag_loss_j"] += abs(tau_drag * p.rotation_speed_rad_s) * rotation_time
    # La energía de giro estimada se paga para mantener omega frente al arrastre.
    energy["rotation_motor_in_j"] += (
        energy["shield_drag_loss_j"] / p.eta_motor
    )
    direction *= -1
    log_stage(3, "Giro 540° e inversión lógica", "Inversión asumida por la secuencia; falta derivarla de la geometría real.")

    # 4. Acoplamiento de lastre al objeto. Make-before-break se aproxima como dos acciones.
    ballast_on_track = False
    ballast_on_object = True
    energy["latch_electrical_in_j"] += 2 * p.latch_energy_j / p.eta_latch
    log_stage(4, "Acoplamiento del lastre", "El objeto cambia su balance de flotabilidad.")

    # 5. Descenso lineal con lastre; energía gravitatoria disponible y generación estimada.
    # Se calcula con peso efectivo en agua: peso menos empuje. No incluye aún la
    # dinámica acoplada objeto-recorrido ni una transferencia completa de momento.
    buoyancy_with_ballast = object_buoyancy_margin_n(p, True)
    downward_force = max(0.0, -buoyancy_with_ballast)
    distance = min(p.vertical_drop_m, p.track_length_m)
    drag = abs(object_drag_force_n(p, p.object_speed_m_s))
    useful_mechanical = max(0.0, downward_force - drag) * distance
    energy["generator_out_j"] += useful_mechanical * p.eta_generator
    energy["object_drag_loss_j"] += min(drag * distance, downward_force * distance)
    energy["gravity_potential_change_j"] -= (
        (p.object_mass_kg + p.ballast_mass_kg) * G * distance
    )
    s = 0.0 if direction < 0 else p.track_length_m
    log_stage(5, "Descenso generador", "Estimación cuasiestática; generación real requiere medir fuerza y velocidad.")

    # 6. Soltar lastre del objeto y fijarlo al recorrido.
    ballast_on_object = False
    ballast_on_track = True
    energy["latch_electrical_in_j"] += 2 * p.latch_energy_j / p.eta_latch
    log_stage(6, "Fijación y rearme", "Lastre vuelve al recorrido; el cierre energético total aún debe verificarse.")

    energy["net_electrical_j"] = (
        energy["generator_out_j"]
        - energy["rotation_motor_in_j"]
        - energy["latch_electrical_in_j"]
    )
    energy["shield_inertia_kgm2"] = shield_inertia_kgm2(p)
    energy["shield_drag_torque_at_nominal_nm"] = shield_drag_torque_nm(
        p, p.rotation_speed_rad_s
    )
    energy["object_buoyancy_without_ballast_N"] = object_buoyancy_margin_n(p, False)
    energy["object_buoyancy_with_ballast_N"] = object_buoyancy_margin_n(p, True)

    return {
        "model": "Kilómetro — gemelo digital básico v0.1",
        "warning": "Modelo exploratorio. No prueba generación neta ni sustituye geometría CAD, CFD o medición.",
        "parameters": asdict(p),
        "stages": stages,
        "energy": {k: round(v, 4) for k, v in energy.items()},
        "interpretation": [
            "El signo de la fuerza de flotación se calcula con masa y volumen desplazado.",
            "El giro de 540° está representado, pero la inversión del objeto aún es un evento lógico.",
            "El arrastre del escudo depende de un coeficiente efectivo que debe medirse.",
            "El saldo eléctrico es parcial: no incluye todos los cambios de energía del sistema completo."
        ]
    }


def main():
    ap = argparse.ArgumentParser(description="Gemelo digital básico exploratorio de Kilómetro")
    ap.add_argument("--longitud", type=float, default=2.0, help="Longitud del recorrido en m")
    ap.add_argument("--diametro", type=float, default=3.0, help="Diámetro del escudo circular en m")
    ap.add_argument("--lastre", type=float, default=10.0, help="Masa del lastre en kg")
    ap.add_argument("--volumen", type=float, default=0.020, help="Volumen desplazado por el objeto sin lastre en m³")
    ap.add_argument("--omega", type=float, default=0.35, help="Velocidad angular nominal en rad/s")
    ap.add_argument("--cd-escudo", type=float, default=0.15, help="Coeficiente efectivo de arrastre del escudo (por calibrar)")
    ap.add_argument("--area-escudo", type=float, default=0.05, help="Área efectiva expuesta del escudo en m² (por calibrar)")
    ap.add_argument("--json", type=str, default="", help="Ruta opcional para guardar resultados JSON")
    args = ap.parse_args()

    p = Params(
        track_length_m=args.longitud,
        shield_diameter_m=args.diametro,
        ballast_mass_kg=args.lastre,
        object_displaced_volume_m3=args.volumen,
        rotation_speed_rad_s=args.omega,
        shield_drag_coefficient=args.cd_escudo,
        shield_effective_area_m2=args.area_escudo,
    )
    result = simulate(p)
    print("KILÓMETRO — GEMELO DIGITAL BÁSICO v0.1")
    print("AVISO:", result["warning"])
    print("\nETAPAS")
    for st in result["stages"]:
        print(f'{st["stage"]}. {st["name"]}: θ={st["theta_deg"]:.1f}°, '
              f's={st["object_position_m"]:.2f} m, '
              f'lastre_objeto={st["ballast_on_object"]}, '
              f'F_neta={st["buoyancy_margin_N"]:.1f} N')
    print("\nENERGÍA (J)")
    for k, v in result["energy"].items():
        print(f"  {k}: {v}")
    if args.json:
        Path(args.json).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"\nJSON guardado en: {args.json}")


if __name__ == "__main__":
    main()
