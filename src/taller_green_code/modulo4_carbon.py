# ==============================
# MODULO 4: Carbon awareness y time/demand shifting
# ==============================
#
# INSTRUCCIONES:
# Implementa las versiones "verde" de cada clase/funcion.
# Las versiones contaminantes estan como referencia.

from dataclasses import dataclass
from typing import Callable
import time
import math


@dataclass
class Job:
    id: str
    duracion_horas: float
    deadline: int
    puede_pausar: bool
    prioridad: int           # 1=critico, 2=normal, 3=diferible


@dataclass
class VentanaCarbon:
    hora: int                # 0-23
    intensidad: float        # gCO2/kWh


# ============================================================
# VERSION CONTAMINANTE — asigna todos los jobs a la hora actual
# ============================================================

class NaiveScheduler:
    def schedule(self, jobs: list[Job], ventanas: list[VentanaCarbon]) -> dict:
        return {j.id: 0 for j in jobs}

# ============================================================
# TAREA: CarbonScheduler
# ============================================================
# Scheduler que minimiza SCI de la cola de jobs.
#
# Algoritmo requerido:
# 1. Clasifica ventanas de 24h en: verde (<100), amarilla (100-250), roja (>250)
# 2. Asigna jobs diferibles (prioridad >= 2) a ventanas verdes usando greedy
# 3. Jobs criticos (prioridad = 1) se asignan a la primera hora disponible
# 4. Calcula SCI_total = suma(E_job * I_ventana) / total_requests_procesados
#
# Metodos:
# - schedule(jobs, ventanas) -> dict[str, int]  (job_id -> hora_inicio)
# - sci_estimado(schedule, jobs, ventanas) -> float
# - carbon_evitado_vs_naive(schedule, jobs, ventanas) -> float  (gCO2)
#
# PISTA: ordena las ventanas por intensidad ascendente.
# Para cada job diferible, busca la ventana verde con menor intensidad.


class CarbonScheduler:
    def schedule(self, jobs: list[Job], ventanas: list[VentanaCarbon]) -> dict:
        pass

    def sci_estimado(self, schedule: dict, jobs: list[Job], ventanas: list[VentanaCarbon]) -> float:
        pass

    def carbon_evitado_vs_naive(self, schedule: dict, jobs: list[Job], ventanas: list[VentanaCarbon]) -> float:
        pass


# ============================================================
# VERSION CONTAMINANTE — llama a la API cada vez
# ============================================================

class NaivePredictor:
    def predict(self, horizon_hours: int) -> list[float]:
        return [300.0] * horizon_hours

# ============================================================
# TAREA: CarbonPredictor
# ============================================================
# Predice intensidad de carbono para las proximas N horas
# usando datos historicos (serie temporal de 30 dias).
#
# Requisitos:
# - fit(historical: list[tuple[int,float]]) -> None
#   entrena con (unix_timestamp, gCO2_kWh)
# - predict(horizon_hours: int) -> list[float]
#   usa promedio movil ponderado + patron diario (24h seasonality)
# - cache: cada prediccion valida por 30min evita recalculo
# - error_mae() -> float  (mean absolute error sobre holdout set)
#
# PISTA: calcula el promedio de intensidad para cada hora del dia (0-23)
# usando los datos historicos. Combina ese patron diario (70%)
# con un promedio movil reciente (30%) para suavizar.


class CarbonPredictor:
    def __init__(self):
        pass

    def fit(self, historical: list[tuple[int, float]]) -> None:
        pass

    def predict(self, horizon_hours: int) -> list[float]:
        pass

    def error_mae(self) -> float:
        pass


# ============================================================
# VERSION CONTAMINANTE — ejecuta sin importar intensidad
# ============================================================

class NoBreaker:
    def check_and_act(self, intensidad: float, job: Job) -> tuple[bool, str]:
        return (True, "sin control")

# ============================================================
# TAREA: EnergyCircuitBreaker
# ============================================================
# Patron Circuit Breaker aplicado a consumo energetico.
#
# Estados: VERDE -> AMARILLO -> ROJO -> VERDE (tras cooldown)
#
# En estado ROJO:
# - Rechaza jobs de prioridad 3
# - Jobs aceptados corren con degradacion
# - Loguea gCO2 evitado por cada accion
#
# Implementa:
# - check_and_act(intensidad: float, job: Job) -> tuple[bool, str]
#   retorna (puede_ejecutar, motivo)
# - get_state() -> str
# - reset() -> None
# - carbon_saved_log() -> list[dict]
#
# Umbrales:
#   UMBRAL_AMARILLO = 150.0 gCO2/kWh
#   UMBRAL_ROJO = 280.0 gCO2/kWh
#   COOLDOWN = 1800 segundos


class EnergyCircuitBreaker:
    UMBRAL_AMARILLO = 150.0
    UMBRAL_ROJO = 280.0
    COOLDOWN_SEGUNDOS = 1800

    def check_and_act(self, intensidad: float, job: Job) -> tuple[bool, str]:
        pass

    def get_state(self) -> str:
        pass

    def reset(self) -> None:
        pass

    def carbon_saved_log(self) -> list[dict]:
        pass
