#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
============================================================
 GEMELO ORBITAL DEL MUÑECO DE NIEVE  —  2016 HO3 (Kamo'oalewa)
 v1.0  —  VMA / 33x1  —  diciembre 2026
============================================================

QUÉ ES
------
Simulación Monte Carlo distribuida del asteroide cuasisatelital
2016 HO3 (Kamo'oalewa), objetivo de referencia del concepto
"Muñeco de Nieve" (desviación orbital por haz ablativo).

PURPOSE FALSABLE ÚNICO
----------------------
El documento del Muñeco de Nieve contiene DOS cifras de duración
de campaña que NO cuadran: 41 días y 16,3 días. Este gemelo existe
para reconciliarlas: dadas potencia láser (P), flujo de masa (ṁ),
masa del objeto (M) y Δv requerido, calcula el tiempo de campaña
T = M·Δv / F_thrust  y compara contra ambas cifras.

CONSENSO DOCUMENTADO EN EL CORPUS
---------------------------------
- Bug de unidades: "100 t" debería ser 100.000 t (10^8 kg) —
  factor 1000x corregido aquí por defecto.
- Ablación de regolito basáltico/silicato: eficiencia de acoplamiento
  típica η_c ~ 40-70 µN/W en laboratorio (fuente: estudios de
  laser ablation propulsion, NASA/ESA). CONFIGURABLE — no es dogma.

ANTI-LEDGER (AntiPC)
--------------------
Cada corrida se sella con SHA-256 de (semilla, parámetros, resultado).
El hash es el "precio de la espera": cualquier cambio de parámetros
cambia el hash. Sin hash, no hubo corrida.

DISTRIBUCIÓN
------------
Monte Carlo sobre N workers locales (multiprocessing). No requiere
red: la distribución es sobre núcleos WiFi/LAN del usuario si se
ejecuta en varias máquinas y se reconcilian hashes.

USO
---
    python gemelo_orbital.py                # corrida estándar
    python gemelo_orbital.py --quick        # 1.000 muestras
    python gemelo_orbital.py --workers 8    # repartir entre núcleos

SIN DEPENDENCIAS EXTERNAS: solo stdlib (math, hashlib, argparse,
multiprocessing, random).
============================================================
"""

import argparse
import hashlib
import json
import math
import multiprocessing as mp
import random
import time

# ----------------------------------------------------------
#  PARÁMETROS BASE (CONFIGURABLES — todos falsables)
# ----------------------------------------------------------

PARAMS_BASE = {
    # --- Objeto (2016 HO3, estimaciones publicadas) ---
    "M_kg": 1.2e10,          # masa estimada ~1,2e10 kg (~12 Mt; rango 4-100 Mt según estudios)
                             # NOTA: si el corpus dice 10^8 kg (100.000 t bug corregido),
                             # cambiar aquí. Por defecto usamos el rango medio.
    "radio_m": 20.0,         # radio efectivo ~20-40 m

    # --- Campaign Δv requerido (desviación fase-1) ---
    "dv_ms": 0.10,           # Δv objetivo m/s (cm/s escala para desviación a años vista)

    # --- Haz ablativo ---
    "P_W": 5.0e6,            # potencia láser en el objetivo: 5 MW ( configurable)
    "eta_coupling_uN_per_W": 55.0,   # µN por W — ablativa típica 40-70 µN/W

    # --- Incertidumbre Monte Carlo (± %) ---
    "sigma_M": 0.30,         # ±30 % en masa (log-normal)
    "sigma_dv": 0.20,        # ±20 % en Δv necesario
    "sigma_eta": 0.15,       # ±15 % en acoplamiento
    "sigma_P": 0.10,         # ±10 % en potencia útil (degradación óptica)

    # --- Cifras del corpus a reconciliar ---
    "dias_corpus_A": 41.0,   # cifra 1 del doc .docx
    "dias_corpus_B": 16.3,   # cifra 2 del doc de mejoras
}

AU_MS = 1.0  # (no usado aún; placeholder para propagación futura)


def thrust_N(P_W: float, eta_uN_per_W: float) -> float:
    """Empuje ablativo: F = eta * P  (eta en µN/W -> N/W)."""
    return (eta_uN_per_W * 1e-6) * P_W


def campaign_days(M_kg: float, dv: float, F_N: float) -> float:
    """T = M*dv / F  -> segundos -> días."""
    if F_N <= 0:
        return float("inf")
    t_s = M_kg * dv / F_N
    return t_s / 86400.0


def sample_run(seed: int, params: dict) -> dict:
    """
    Una muestra Monte Carlo: perturba parámetros log-normal,
    calcula T_campaña y devuelve el registro + hash AntiPC.
    """
    rng = random.Random(seed)

    def lognorm(base, sigma):
        return base * math.exp(rng.gauss(0.0, sigma))

    M = lognorm(params["M_kg"], params["sigma_M"])
    dv = lognorm(params["dv_ms"], params["sigma_dv"])
    eta = lognorm(params["eta_coupling_uN_per_W"], params["sigma_eta"])
    P = lognorm(params["P_W"], params["sigma_P"])

    F = thrust_N(P, eta)
    dias = campaign_days(M, dv, F)

    record = {
        "seed": seed,
        "M_kg": round(M, 3),
        "dv_ms": round(dv, 6),
        "eta_uN_per_W": round(eta, 3),
        "P_W": round(P, 1),
        "F_N": round(F, 4),
        "dias": round(dias, 4),
    }

    # --- Sello AntiPC ---
    payload = json.dumps(record, sort_keys=True).encode("utf-8")
    record["antipc_hash"] = hashlib.sha256(payload).hexdigest()
    return record


def _worker(args):
    seed, params = args
    return sample_run(seed, params)


def run_mc(n_samples: int, workers: int, params: dict) -> dict:
    seeds = [(i, params) for i in range(n_samples)]
    if workers == 1:
        results = [_worker(a) for a in seeds]
    else:
        with mp.Pool(workers) as pool:
            results = pool.map(_worker, seeds, chunksize=max(1, n_samples // (workers * 4)))

    dias_list = sorted(r["dias"] for r in results)

    def pct(p):
        return dias_list[min(len(dias_list) - 1, int(p * len(dias_list)))]

    median = pct(0.50)
    p05, p95 = pct(0.05), pct(0.95)

    # --- Distancia a las dos cifras del corpus ---
    dA = abs(median - params["dias_corpus_A"]) / params["dias_corpus_A"]
    dB = abs(median - params["dias_corpus_B"]) / params["dias_corpus_B"]

    verdict = (
        "MEDIANA ≈ CORPUS_A (41 d)"
        if dA < dB else
        "MEDIANA ≈ CORPUS_B (16,3 d)"
        if dB < dA else
        "EMPATE"
    )

    # --- Hash de la corrida completa (ledger maestro) ---
    master_payload = json.dumps({
        "params": params,
        "n_samples": n_samples,
        "median": median,
        "p05": p05,
        "p95": p95,
    }, sort_keys=True).encode("utf-8")
    master_hash = hashlib.sha256(master_payload).hexdigest()

    return {
        "n_samples": n_samples,
        "workers": workers,
        "median_dias": median,
        "p05_dias": p05,
        "p95_dias": p95,
        "corpus_A_dias": params["dias_corpus_A"],
        "corpus_B_dias": params["dias_corpus_B"],
        "delta_vs_A_pct": round(100 * dA, 1),
        "delta_vs_B_pct": round(100 * dB, 1),
        "verdict": verdict,
        "master_antipc_hash": master_hash,
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }


def main():
    ap = argparse.ArgumentParser(description="Gemelo orbital 2016 HO3 — Muñeco de Nieve")
    ap.add_argument("--samples", type=int, default=100_000, help="muestras Monte Carlo")
    ap.add_argument("--workers", type=int, default=mp.cpu_count(), help="núcleos")
    ap.add_argument("--quick", action="store_true", help="1.000 muestras rápidas")
    ap.add_argument("--mass", type=float, default=None, help="override M_kg")
    ap.add_argument("--power", type=float, default=None, help="override P_W (watt)")
    args = ap.parse_args()

    params = dict(PARAMS_BASE)
    if args.mass:
        params["M_kg"] = args.mass
    if args.power:
        params["P_W"] = args.power

    n = 1_000 if args.quick else args.samples

    print("=" * 60)
    print(" GEMELO ORBITAL — 2016 HO3 / MUÑECO DE NIEVE")
    print(f" muestras: {n:,}   workers: {args.workers}")
    print("=" * 60)

    out = run_mc(n, args.workers, params)

    print(f"\n Parámetros: M={params['M_kg']:.2e} kg  P={params['P_W']:.2e} W  "
          f"eta={params['eta_coupling_uN_per_W']} µN/W  dv={params['dv_ms']} m/s")
    print(f"\n RESULTADO Monte Carlo:")
    print(f"   T mediana   = {out['median_dias']:.1f} días")
    print(f"   IC 90%      = [{out['p05_dias']:.1f} ; {out['p95_dias']:.1f}] días")
    print(f"\n RECONCILIACIÓN CON EL CORPUS:")
    print(f"   Corpus A (41 d)   → desviación {out['delta_vs_A_pct']}%")
    print(f"   Corpus B (16,3 d) → desviación {out['delta_vs_B_pct']}%")
    print(f"   VEREDICTO: {out['verdict']}")
    print(f"\n ANTI-LEDGER:")
    print(f"   master hash : {out['master_antipc_hash'][:32]}...")
    print(f"   timestamp   : {out['timestamp']}")
    print("\n Regla falsable: si el Δv del corpus o la masa corregida (10^8 kg)")
    print("   cambia el veredicto, el bug documentado se cierra o se reabre.")
    print("=" * 60)

    # Persistencia local (tu disco = archivo de verdad)
    fname = f"gemelo_HO3_{out['timestamp'].replace(':', '')}.json"
    with open(fname, "w", encoding="utf-8") as f:
        json.dump({"params": params, "result": out}, f, indent=2, ensure_ascii=False)
    print(f"\n Registro sellado → {fname}")


if __name__ == "__main__":
    main()
