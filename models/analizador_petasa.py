# Proyecto Prometeo - Reto #01: Operación PET-Zero
# Motor evolutivo v0.2: Generación y cribado in silico de variantes de IsPETase

import random
from dataclasses import dataclass
from typing import List, Tuple

SECUENCIA_PETASA_BASE = (
    "MNFPRASRLMQAAVLGGLMAVSAAATAQTNPYARGPNPTAASLEASAGPFTVRSFTVSRPS"
    "GYGAGTVYYPTNAGGTVGAIAIVPGYTARQSSIKWWGPRLASHGFVVITIDTNSTLDQPS"
    "SRSSQQMAALRQVASLNGTSSSPIYGKVDTARMGVMGWSMGGGGSLISAANNPSLKAAAP"
    "QAPWDSSTNFSSVTVPTLIFACENDSIAPVNSSALPIYDSMSRNAKQFLEINGGSHSCANS"
    "GNSNQALIGKKGVAWMKRFMDNDTRYSTFACENPNSTRVSDFRTANCSLEDPAANKARKE"
    "AARV"
)

# Posiciones protegidas (índices 0-based aproximados de la tríada catalítica y sitios críticos)
POSICIONES_PROTEGIDAS = {159, 205, 236}
AMINOACIDOS = "ACDEFGHIKLMNPQRSTVWY"

# Escala simplificada de contribución a termoestabilidad e interacción con polímero PET
PESO_ESTABILIDAD = {
    "W": 1.8, "Y": 1.5, "F": 1.4, "I": 1.2, "V": 1.1, "L": 1.1,
    "P": 1.3, "A": 0.8, "T": 0.7, "S": 0.6, "N": 0.5, "Q": 0.5,
    "G": 0.4, "M": 0.6, "C": 0.9, "H": 0.7, "R": 0.3, "K": 0.3,
    "D": 0.2, "E": 0.2
}

@dataclass
class VarianteEnzimatica:
    nombre: str
    secuencia: str
    mutaciones: List[str]
    puntuacion_aptitud: float

def calcular_aptitud(secuencia: str) -> float:
    """Evalúa la aptitud teórica combinando estabilidad térmica y balance hidrofóbico."""
    score_estabilidad = sum(PESO_ESTABILIDAD.get(aa, 0.5) for aa in secuencia)
    hidrofobicos = sum(secuencia.count(aa) for aa in "AILMFWV")
    ratio_hidro = hidrofobicos / len(secuencia)
    # Penalización si la hidrofobicidad es demasiado alta (riesgo de agregación)
    penalizacion = abs(ratio_hidro - 0.42) * 100
    return round(score_estabilidad - penalizacion, 3)

def generar_variante(secuencia_base: str, num_mutaciones: int = 3) -> Tuple[str, List[str]]:
    """Introduce mutaciones puntuales evitando destruir la tríada catalítica."""
    lista_aa = list(secuencia_base)
    posiciones_disponibles = [
        i for i in range(28, len(lista_aa)) if i not in POSICIONES_PROTEGIDAS
    ]
    posiciones_elegidas = random.sample(posiciones_disponibles, num_mutaciones)
    historial_mutaciones = []

    for pos in posiciones_elegidas:
        original = lista_aa[pos]
        candidatos = [aa for aa in AMINOACIDOS if aa != original]
        nuevo = random.choice(candidatos)
        lista_aa[pos] = nuevo
        historial_mutaciones.append(f"{original}{pos + 1}{nuevo}")

    return "".join(lista_aa), historial_mutaciones

def ejecutar_cribado_evolutivo(generaciones: int = 500, top_k: int = 5):
    aptitud_base = calcular_aptitud(SECUENCIA_PETASA_BASE)
    print("==========================================================")
    print("  PROYECTO PROMETEO — MOTOR EVOLUTIVO PET-ZERO (v0.2)")
    print("==========================================================")
    print(f"Aptitud Enzima Silvestre (Wild-Type): {aptitud_base}\n")
    print(f"Simulando {generaciones} variantes candidatas en silico...")

    mejores: List[VarianteEnzimatica] = []

    for i in range(1, generaciones + 1):
        sec_mutada, muts = generar_variante(SECUENCIA_PETASA_BASE, num_mutaciones=3)
        score = calcular_aptitud(sec_mutada)
        if score > aptitud_base:
            mejores.append(
                VarianteEnzimatica(
                    nombre=f"PROM-PET-{i:03d}",
                    secuencia=sec_mutada,
                    mutaciones=muts,
                    puntuacion_aptitud=score
                )
            )

    mejores.sort(key=lambda v: v.puntuacion_aptitud, reverse=True)
    top_candidatas = mejores[:top_k]

    print(f"\nTop {len(top_candidatas)} variantes candidatas detectadas:\n")
    for idx, var in enumerate(top_candidatas, start=1):
        mejora = ((var.puntuacion_aptitud - aptitud_base) / aptitud_base) * 100
        print(f"#{idx} | {var.nombre} | Aptitud: {var.puntuacion_aptitud} (+{mejora:.2f}%)")
        print(f"    Mutaciones: {', '.join(var.mutaciones)}")

    print("\nSiguiente paso: Validar Top 3 con predicción estructural 3D (ESM-2 / AlphaFold).")

if __name__ == "__main__":
    random.seed(42)
    ejecutar_cribado_evolutivo(generaciones=1000, top_k=5)
