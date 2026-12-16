# Proyecto Prometeo - Reto #01: Operación PET-Zero
# Script inicial de análisis de secuencia de la enzima IsPETase (Ideonella sakaiensis)

SECUENCIA_PETASA_BASE = (
    "MNFPRASRLMQAAVLGGLMAVSAAATAQTNPYARGPNPTAASLEASAGPFTVRSFTVSRPS"
    "GYGAGTVYYPTNAGGTVGAIAIVPGYTARQSSIKWWGPRLASHGFVVITIDTNSTLDQPS"
    "SRSSQQMAALRQVASLNGTSSSPIYGKVDTARMGVMGWSMGGGGSLISAANNPSLKAAAP"
    "QAPWDSSTNFSSVTVPTLIFACENDSIAPVNSSALPIYDSMSRNAKQFLEINGGSHSCANS"
    "GNSNQALIGKKGVAWMKRFMDNDTRYSTFACENPNSTRVSDFRTANCSLEDPAANKARKE"
    "AARV"
)

# Residuos clave de la tríada catalítica (Ser160, Asp206, His237 en numeración estándar)
TRIADA_CATALITICA = {"Ser": 160, "Asp": 206, "His": 237}

def analizar_enzima(secuencia: str):
    longitud = len(secuencia)
    hidrofobicos = sum(secuencia.count(aa) for aa in "AILMFWV")
    porcentaje_hidrofobico = (hidrofobicos / longitud) * 100

    print("=== PROYECTO PROMETEO: RETO #01 (PET-ZERO) ===")
    print(f"Longitud de la secuencia: {longitud} aminoácidos")
    print(f"Porcentaje de residuos hidrofóbicos: {porcentaje_hidrofobico:.2f}%")
    print(f"Tríada catalítica objetivo a preservar: {TRIADA_CATALITICA}")
    print("\nEstado: Lista para evaluar mutaciones puntuales mediante ESM-2.")

if __name__ == "__main__":
    analizar_enzima(SECUENCIA_PETASA_BASE)
