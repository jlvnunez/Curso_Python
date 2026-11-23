import math
import os
import random
import time

# Configurações visuais e cores ANSI
VERDE_ESCURO = "\033[32m"
VERDE_CLARO = "\033[92m"
AMARELO = "\033[93m"
VERMELHO = "\033[91m"
AZUL = "\033[94m"
MAGENTA = "\033[95m"
CIANO = "\033[96m"
MARROM = "\033[33m"
BRANCO = "\033[97m"
RESET = "\033[0m"

CORES_LUZES = [VERMELHO, AMARELO, AZUL, MAGENTA, CIANO, BRANCO]
CHARS_FOLHAS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ@#$%&*+=")

# Dimensões da tela no terminal
LARGURA = 70
ALTURA = 36


def gerar_pontos_arvore():
  pontos = []

  # 1. Estrela no topo
  for i in range(40):
    ang = (i / 40) * 2 * math.pi
    raio = 1.6 if i % 2 == 0 else 0.6
    x = raio * math.cos(ang)
    y = -13.5 + raio * math.sin(ang)
    pontos.append((x, y, 0.0, "estrela", AMARELO))

  # 2. Camadas da árvore (4 níveis sobrepostos como no código original)
  camadas = [
      (-12.0, -5.0, 5.5),  # (topo_y, base_y, raio_max)
      (-7.5, 0.5, 8.5),
      (-2.5, 6.5, 11.5),
      (3.0, 12.0, 14.5),
  ]

  for topo_y, base_y, raio_max in camadas:
    passos_y = int((base_y - topo_y) * 3.5)
    for iy in range(passos_y):
      progresso = iy / passos_y
      y = topo_y + progresso * (base_y - topo_y)
      raio_atual = progresso * raio_max

      # Densidade proporcional à circunferência
      num_pontos = max(8, int(raio_atual * 7))
      for ia in range(num_pontos):
        ang = (ia / num_pontos) * 2 * math.pi + (iy * 0.2)
        # Pequena variação orgânica nos galhos
        r = raio_atual * (0.85 + 0.15 * math.sin(ang * 5))
        x = r * math.cos(ang)
        z = r * math.sin(ang)

        # ~10% dos pontos viram luzes coloridas
        if random.random() < 0.10:
          cor = random.choice(CORES_LUZES)
          pontos.append((x, y, z, "luz", cor))
        else:
          cor = VERDE_CLARO if random.random() > 0.4 else VERDE_ESCURO
          pontos.append((x, y, z, "folha", cor))

  # 3. Tronco
  for iy in range(6):
    y = 12.0 + iy * 0.6
    for ia in range(16):
      ang = (ia / 16) * 2 * math.pi
      x = 2.0 * math.cos(ang)
      z = 2.0 * math.sin(ang)
      pontos.append((x, y, z, "tronco", MARROM))

  return pontos


def renderizar():
  pontos = gerar_pontos_arvore()
  angulo = 0.0
  frame = 0

  # Oculta o cursor para a animação ficar limpa
  print("\033[?25l", end="")

  try:
    while True:
      # Cria o buffer da tela e o Z-buffer (profundidade 3D)
      tela = [[" " for _ in range(LARGURA)] for _ in range(ALTURA)]
      z_buffer = [[-999.0 for _ in range(LARGURA)] for _ in range(ALTURA)]

      cos_a = math.cos(angulo)
      sin_a = math.sin(angulo)

      for x, y, z, tipo, cor in pontos:
        # Rotação 3D no eixo Y
        xr = x * cos_a - z * sin_a
        zr = x * sin_a + z * cos_a

        # Projeção 3D para 2D (ajustando proporção dos caracteres do terminal)
        escala = 28.0 / (28.0 + zr)
        proj_x = int(LARGURA / 2 + xr * escala * 1.9)
        proj_y = int(ALTURA / 2 + y * escala)

        if 0 <= proj_x < LARGURA and 0 <= proj_y < ALTURA:
          # Desenha apenas o ponto mais próximo da câmera
          if zr > z_buffer[proj_y][proj_x]:
            z_buffer[proj_y][proj_x] = zr

            if tipo == "estrela":
              char = "*" if (frame + proj_x) % 4 != 0 else "+"
            elif tipo == "luz":
              # Faz as luzes piscarem alternadamente
              char = "o" if (frame + int(x * 10)) % 6 < 3 else "@"
            elif tipo == "tronco":
              char = "#"
            else:
              # Escolhe letras diferentes dependendo da profundidade
              idx = int((zr + 15) * 3 + frame * 0.2) % len(CHARS_FOLHAS)
              char = CHARS_FOLHAS[idx]

            tela[proj_y][proj_x] = f"{cor}{char}{RESET}"

      # Move o cursor para o topo sem limpar a tela (evita piscar/flicker)
      saida = "\033[H" + "\n".join("".join(linha) for linha in tela)
      saida += f"\n{BRANCO}  rotation: {math.degrees(angulo) % 360:6.2f}° | Pressione Ctrl+C para sair{RESET}"
      print(saida, end="", flush=True)

      angulo += 0.08
      frame += 1
      time.sleep(0.05)

  except KeyboardInterrupt:
    # Restaura o cursor ao sair
    print("\033[?25h\nFeliz Natal!")


if __name__ == "__main__":
  os.system("cls" if os.name == "nt" else "clear")
  renderizar()
