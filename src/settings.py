# Configurações da tela
SCREEN_WIDTH = 1400
SCREEN_HEIGHT = 750
TITLE = "Coleta de Moedas - UNINTER"
FPS = 60

# Cores (RGB)
WHITE = (229, 240, 254)
BLACK = (0, 0, 0)
BLUE = (52, 81, 179)
ORANGE = (255, 112, 74)

# Configurações dos personagens
CHARACTERS_DATA = {
    "Amarelo": {
        "color": "Yellow",
        "habilidade": "Plana no Ar",
        "img": "front.png"
    },
    "Verde": {
        "color": "Green",
        "habilidade": "Mais Vida",
        "img": "front.png"
    },
    "Roxo": {
        "color": "Purple",
        "habilidade": "Pulo Alto",
        "img": "front.png" 
    },
}
CHARACTERS = list(CHARACTERS_DATA.keys())

FONT_NAME = None

# Mapa
LEVEL_MAP = [
    "               C       W  A  W                      ",
    "                W   B W LJJJK  W B  W                ",
    "           LJK   LJJJK          LJJK                 ",
    "      LJK                                             ",
    " LJK                                     W B C W       ",
    "WC   A                A    C W            LJJJK        ",
    " IGGGGGGGGGGGGGGGGGGGGGGGGGGH       LJK                ",
    " DEEEEEEEEEEEEEEEEEEEEEEEEEEF                            ",
    "                                                         ",
    "                                                         ",
    "                                         LJK          ",
    "                                              W  B CW ",
    "                                               LJJJK  ",
]

# A = Mouse, B = Slime 
# C = Coin
# D = Terra Esquerda, E = Terra Meio, F = Terra Direita
# I = Grama esquerda, G = Grama Meio, H = Grama Direita
# L = Grama Ar Esquerda, J = Grama Ar Meio, K = Grama Ar Direita