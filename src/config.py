# ---------------------------------------------------------------------------
# config.py — parametros simples em pt-br
# ---------------------------------------------------------------------------

# Indice da camera (0 = webcam padrao)
CAMERA_INDEX = 0

# Parametros do detector Haar Cascade
ESCALA_DETECCAO = 1.15    # quanto menor, mais sensivel (e lento)
MIN_VIZINHOS    = 5       # numero minimo de vizinhos para validar a deteccao

# Debounce em segundos para trocar de estado
DEBOUNCE_PERDER   = 0.6   # tempo sem rosto antes de pausar
DEBOUNCE_RETOMAR  = 0.4   # tempo com rosto antes de tocar de novo
