# Assistente de Pausa

Pausa e retoma o video do navegador automaticamente. Se o rosto some da webcam por alguns segundos, o script envia a tecla **espaco**; quando voce volta, a tecla e enviada de novo para dar play.

## Requisitos

- macOS 12+ com webcam
- Python 3.9 ou superior
- Permissao de **Acessibilidade** concedida ao Terminal (obrigatorio para enviar teclas)

## Instalacao rapida

```bash
# Dentro do repo
cd src
chmod +x setup.sh
./setup.sh
```

Ou execute diretamente a partir da raiz depois de criarmos o `Makefile`:

```bash
make setup
```

## Uso

```bash
make run        # da raiz, usa a .venv automaticamente
# ou dentro de src/
source .venv/bin/activate
python main.py
```

1. Abra o video no navegador (YouTube, Netflix, etc.) e deixe a aba focada.
2. Execute o script; a janela mostra o preview com o status **ASSISTINDO/NAO ASSISTINDO**.
3. Saiu da cadeira? O script aguarda `DEBOUNCE_PERDER` segundos sem rosto e pausa.
4. Voltou? Depois de `DEBOUNCE_RETOMAR` segundos com o rosto visivel ele envia espaco novamente.
5. Teclas uteis: **Q** fecha, **T** dispara um teste manual de espaco.

## Parametros (`config.py`)

| Parametro | Padrao | Descricao |
|---|---|---|
| `CAMERA_INDEX` | 0 | Qual webcam o OpenCV abre |
| `ESCALA_DETECCAO` | 1.15 | Sensibilidade do Haar Cascade (menor = mais sensivel) |
| `MIN_VIZINHOS` | 5 | Quantos vizinhos confirmam o mesmo rosto |
| `DEBOUNCE_PERDER` | 0.6 s | Tempo continuo sem rosto antes de pausar |
| `DEBOUNCE_RETOMAR` | 0.4 s | Tempo continuo com rosto antes de retomar |

Aumente os tempos se quiser menos sensibilidade.

## Permissao de Acessibilidade

macOS → **Ajustes do Sistema → Privacidade e seguranca → Acessibilidade** → adicione o Terminal (Terminal.app, iTerm2, Warp, etc.). Sem isso o macOS bloqueia o envio da tecla.

## Estrutura

```
src/
  config.py
  main.py
  requirements.txt
  setup.sh
  README.md
  .venv/
```

## Solucao de problemas

| Sintoma | Solucao |
|---|---|
| Camera nao abre | Ajuste em Ajustes do Sistema → Privacidade → Camera |
| Espaco nao funciona | Verifique a permissao de Acessibilidade e use **T** para testar |
| Preview travado | Feche outros apps que usam a webcam |
| Nao quer usar Make | Rode direto `python main.py` dentro de `src` |
