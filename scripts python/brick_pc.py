import pygame
import random
import sys
import math
import wave
import struct
import io

# Inicializa o áudio e o Pygame
pygame.mixer.pre_init(44100, -16, 1, 512)
pygame.init()

# Função para gerar sons retrô na memória (sem precisar de arquivos externos)
def gerar_som(frequencia, duracao_ms, tipo="quadrada"):
    taxa_amostragem = 44100
    num_amostras = int(taxa_amostragem * (duracao_ms / 1000.0))
    buffer = io.BytesIO()

    with wave.open(buffer, 'wb') as arquivo_wav:
        arquivo_wav.setnchannels(1)
        arquivo_wav.setsampwidth(2)
        arquivo_wav.setframerate(taxa_amostragem)

        for i in range(num_amostras):
            t = float(i) / taxa_amostragem
            # Diminui o volume gradualmente no final para não dar estalo
            envelope = max(0.0, 1.0 - (i / num_amostras))
            
            if tipo == "quadrada":
                valor = 1.0 if math.sin(2.0 * math.pi * frequencia * t) >= 0 else -1.0
            else:
                valor = math.sin(2.0 * math.pi * frequencia * t)
                
            amostra = int(valor * envelope * 8000)
            arquivo_wav.writeframes(struct.pack('<h', amostra))

    buffer.seek(0)
    return pygame.mixer.Sound(buffer)

# Criando os efeitos sonoros
som_batida = gerar_som(440, 60, "senoide")     # Bate na barra/parede
som_bloco = gerar_som(660, 90, "quadrada")     # Quebra bloco
som_powerup = gerar_som(980, 180, "quadrada")  # Pega bola extra

# Configurações da tela
LARGURA, ALTURA = 600, 700
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Python Brick Breaker")
relogio = pygame.time.Clock()
fonte = pygame.font.SysFont("Arial", 24, bold=True)

# Cores (Estilo Neon)
FUNDO = (15, 18, 35)
BRANCO = (255, 255, 255)
CIANO = (0, 240, 255)
ROSA = (255, 50, 180)
AMARELO = (255, 220, 0)
CORES_BLOCOS = [
    (255, 60, 100),
    (255, 160, 40),
    (50, 220, 130),
    (60, 160, 255),
]

def criar_bola(x, y, dx=4, dy=-5):
    return {"rect": pygame.Rect(x, y, 14, 14), "dx": dx, "dy": dy}

def iniciar_jogo():
    paddle = pygame.Rect(LARGURA // 2 - 60, ALTURA - 50, 120, 16)
    balls = [criar_bola(LARGURA // 2, ALTURA - 70)]
    powerups = []
    bricks = []
    
    linhas, colunas = 5, 8
    largura_bloco = (LARGURA - 60) // colunas
    altura_bloco = 28

    for linha in range(linhas):
        for coluna in range(colunas):
            x = 30 + coluna * largura_bloco
            y = 80 + linha * (altura_bloco + 8)
            rect = pygame.Rect(x, y, largura_bloco - 6, altura_bloco)
            bricks.append({"rect": rect, "cor": CORES_BLOCOS[linha % len(CORES_BLOCOS)]})
            
    return paddle, balls, powerups, bricks, 0, 0

paddle, balls, powerups, bricks, score, combo = iniciar_jogo()
vel_paddle = 8

# Loop principal
rodando = True
while rodando:
    tela.fill(FUNDO)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        # Reiniciar ao apertar R
        if evento.type == pygame.KEYDOWN and evento.key == pygame.K_r:
            if len(balls) == 0 or len(bricks) == 0:
                paddle, balls, powerups, bricks, score, combo = iniciar_jogo()

    # Controles (Setas Esquerda e Direita)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.x -= vel_paddle
    if keys[pygame.K_RIGHT] and paddle.right < LARGURA:
        paddle.x += vel_paddle

    # Atualizar bolas
    for ball in balls[:]:
        rect = ball["rect"]
        rect.x += ball["dx"]
        rect.y += ball["dy"]

        # Colisão com paredes e teto
        if rect.left <= 0 or rect.right >= LARGURA:
            ball["dx"] *= -1
            som_batida.play()
        if rect.top <= 0:
            ball["dy"] *= -1
            som_batida.play()

        # Caiu fora da tela
        if rect.top > ALTURA:
            balls.remove(ball)
            continue

        # Colisão com a barra
        if rect.colliderect(paddle) and ball["dy"] > 0:
            ball["dy"] *= -1
            combo = 0
            som_batida.play()

        # Colisão com blocos
        for brick in bricks[:]:
            if rect.colliderect(brick["rect"]):
                bricks.remove(brick)
                ball["dy"] *= -1
                combo += 1
                score += 100 * combo
                som_bloco.play()

                if random.random() < 0.25:
                    p_rect = pygame.Rect(brick["rect"].centerx - 10, brick["rect"].centery, 20, 20)
                    powerups.append(p_rect)
                break

        pygame.draw.ellipse(tela, ROSA, rect)

    # Atualizar power-ups
    for p in powerups[:]:
        p.y += 4
        pygame.draw.rect(tela, AMARELO, p, border_radius=5)

        if p.colliderect(paddle):
            powerups.remove(p)
            som_powerup.play()
            balls.append(criar_bola(paddle.centerx, paddle.top - 20, random.choice([-4, 4]), -5))
        elif p.top > ALTURA:
            powerups.remove(p)

    # Desenhar blocos e barra
    for brick in bricks:
        pygame.draw.rect(tela, brick["cor"], brick["rect"], border_radius=6)
    pygame.draw.rect(tela, CIANO, paddle, border_radius=8)

    # Placar
    texto_hud = fonte.render(f"SCORE: {score}   COMBO: {combo}x", True, BRANCO)
    tela.blit(texto_hud, (20, 20))

    # Mensagens de Fim de Jogo
    if len(balls) == 0:
        msg = fonte.render("FIM DE JOGO! Aperte R para reiniciar", True, ROSA)
        tela.blit(msg, (LARGURA // 2 - msg.get_width() // 2, ALTURA // 2))
    elif len(bricks) == 0:
        msg = fonte.render("VOCÊ VENCEU! Aperte R para reiniciar", True, CIANO)
        tela.blit(msg, (LARGURA // 2 - msg.get_width() // 2, ALTURA // 2))

    pygame.display.flip()
    relogio.tick(60)

pygame.quit()
sys.exit()
