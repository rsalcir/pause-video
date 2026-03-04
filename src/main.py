"""Monitoramento simples: pausa video ao sumir o rosto."""

import sys
import time
import subprocess
from typing import Optional, List, Tuple

import cv2
from pynput.keyboard import Controller, Key

import config

# Controlador global do teclado
teclado = Controller()
_acessibilidade_ok: Optional[bool] = None
# Carregamos o classificador Haar Cascade do OpenCV
CASCADE_PATH = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
classificador = cv2.CascadeClassifier(CASCADE_PATH)
if classificador.empty():
    print(f"[ERRO] Nao foi possivel carregar o classificador em {CASCADE_PATH}.")
    sys.exit(1)


# Funcao: testa se o macOS ja liberou o acesso de acessibilidade
def testar_acessibilidade() -> None:
    global _acessibilidade_ok
    try:
        teclado.press(Key.shift)
        teclado.release(Key.shift)
        _acessibilidade_ok = True
        print("[OK] Permissao de acessibilidade detectada.")
    except Exception:
        _acessibilidade_ok = False
        print("[ALERTA] O Terminal ainda nao tem acesso em Acessibilidade.")
        print("         Ajuste em Preferencias do Sistema → Privacidade → Acessibilidade.")


# Funcao: envia espaco (pynput ou fallback com osascript)
def pressionar_espaco() -> None:
    global _acessibilidade_ok
    try:
        teclado.press(Key.space)
        teclado.release(Key.space)
        if _acessibilidade_ok is not True:
            print("[OK] Tecla enviada via pynput.")
        _acessibilidade_ok = True
        return
    except Exception:
        _acessibilidade_ok = False

    try:
        resultado = subprocess.run(
            ["osascript", "-e", 'tell application "System Events" to key code 49'],
            capture_output=True, timeout=1,
        )
        if resultado.returncode == 0:
            print("[OK] Tecla enviada via osascript.")
        else:
            erro = resultado.stderr.decode().strip()
            print(f"[ERRO] osascript falhou: {erro}")
            print("       Ative a permissao de Acessibilidade para o Terminal.")
    except Exception as exc:
        print(f"[ERRO] Nao foi possivel enviar a tecla: {exc}")


# Funcao: roda a deteccao e devolve a lista de caixas encontradas
def detectar_rostos(frame_gray) -> List[Tuple[int, int, int, int]]:
    rostos = classificador.detectMultiScale(
        frame_gray,
        scaleFactor=config.ESCALA_DETECCAO,
        minNeighbors=config.MIN_VIZINHOS,
        minSize=(60, 60),
    )
    return list(rostos)


# Funcao: determina se ainda ha rosto visivel
def esta_assistindo(face_detectada: bool) -> bool:
    return face_detectada


# Funcao: desenha o overlay com status e bounding boxes
def desenhar_overlay(frame, detections, assistindo, mensagem_extra: Optional[str]):
    altura, largura = frame.shape[:2]

    if detections:
        for (x, y, w, h) in detections:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 215, 0), 2)

    cor_barra = (0, 180, 0) if assistindo else (0, 0, 200)
    texto = "ASSISTINDO" if assistindo else "NAO ASSISTINDO"
    cv2.rectangle(frame, (0, 0), (largura, 42), cor_barra, -1)
    cv2.putText(frame, texto, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

    if mensagem_extra:
        (tw, _), _ = cv2.getTextSize(mensagem_extra, cv2.FONT_HERSHEY_SIMPLEX, 0.55, 1)
        cv2.rectangle(frame, (0, altura - 30), (tw + 14, altura), (0, 0, 180), -1)
        cv2.putText(frame, mensagem_extra, (6, altura - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)

    return frame


# Funcao principal: captura webcam e controla play/pause
def main() -> None:
    camera = cv2.VideoCapture(config.CAMERA_INDEX)
    if not camera.isOpened():
        print(f"[ERRO] Nao consegui abrir a camera {config.CAMERA_INDEX}.")
        sys.exit(1)

    print("[INFO] Monitoramento iniciado. Foque a aba do video e olhe para a tela.")
    print("[INFO] Pressione Q para sair ou T para testar o espaco manualmente.")

    testar_acessibilidade()

    assistindo = True
    marcador = None

    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                print("[AVISO] Frame perdido, tentando novamente...")
                continue

            frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            rostos = detectar_rostos(frame_gray)
            rosto_visivel = bool(rostos)

            desejado = esta_assistindo(rosto_visivel)
            agora = time.monotonic()

            if assistindo and (not desejado):
                marcador = marcador or agora
                if agora - marcador >= config.DEBOUNCE_PERDER:
                    assistindo = False
                    marcador = None
                    pressionar_espaco()
                    print("[ACAO] Video pausado: nenhum rosto encontrado.")
            elif (not assistindo) and desejado:
                marcador = marcador or agora
                if agora - marcador >= config.DEBOUNCE_RETOMAR:
                    assistindo = True
                    marcador = None
                    pressionar_espaco()
                    print("[ACAO] Video retomado: rosto detectado novamente.")
            else:
                marcador = None

            alerta = None
            if _acessibilidade_ok is False:
                alerta = "Ative a permissao de acessibilidade para enviar espaco."

            frame = desenhar_overlay(frame, rostos, assistindo, alerta)

            cv2.imshow("Assistente de Pausa — Q sai / T testa", frame)
            tecla = cv2.waitKey(1) & 0xFF
            if tecla == ord('q'):
                break
            if tecla == ord('t'):
                print("[TESTE] Enviando espaco manualmente.")
                pressionar_espaco()

    finally:
        camera.release()
        cv2.destroyAllWindows()
        print("[INFO] Monitoramento encerrado.")


if __name__ == "__main__":
    main()
