# Documentação do Jogo: Coleta de Moedas - UNINTER

## Visão Geral do Projeto

Este é um jogo de plataforma 2D desenvolvido em Python utilizando a biblioteca Pygame. O objetivo principal do jogo é coletar moedas espalhadas pelo mapa enquanto o jogador desvia de obstáculos e inimigos. O projeto conta com um sistema de seleção de personagens com habilidades únicas, câmera fluida que segue o jogador, inteligência artificial básica para patrulha de inimigos e suporte a empacotamento com o PyInstaller.

## Estrutura de Arquivos e Módulos

### 1. settings.py
Este arquivo concentra todas as constantes, configurações globais e definições do jogo.

* Configurações de tela: Define a largura (1400px), altura (750px), título da janela e taxa de quadros (60 FPS).

* Paleta de Cores: Contém os valores RGB para as cores padrão do sistema (Branco, Preto, Azul e Laranja).

* Dados dos Personagens: Define os nomes, cores dos sprites e as habilidades específicas de cada herói selecionável.

* Matriz do Mapa (LEVEL_MAP): Uma representação em formato de strings (grade de caracteres) que determina o posicionamento de blocos de grama, terra, moedas, inimigos e barreiras invisíveis.

### 2. utils.py
Contém funções utilitárias do sistema.

* Função resource_path: Essencial para gerenciar caminhos de arquivos de assets (imagens e sons). Ela garante que o jogo encontre os arquivos corretamente tanto rodando o script nativo (.py) quanto executando um arquivo compilado (.exe) via PyInstaller, utilizando a variável temporária do sistema.

### 3. main.py / menu.py
Responsável pelo fluxo inicial do jogo e telas de interface.

* Função menu_selection: Gerencia a tela inicial de seleção de personagens. Toca música de fundo dedicada, exibe a lista de personagens disponíveis e atualiza o painel lateral dinamicamente mostrando o sprite e a habilidade especial de quem estiver selecionado. Retorna o personagem escolhido para inicializar a partida.

* Funções auxiliares de desenho: Métodos genéricos para desenhar caixas de texto centralizadas e painéis com bordas arredondadas.

### 4. camera.py
Gerencia a visualização dinâmica do cenário.

* Classe Camera: Utiliza um objeto do tipo Rect do Pygame para deslocar os elementos renderizados na tela com base na posição do jogador.

* Centralização e Limites: O foco da câmera calcula o centro do jogador em relação à metade da tela e limita o movimento no eixo X para nunca exibir áreas vazias antes do início do nível (x mínimo fixado em 0).

### 5. background.py
Cria a ilusão de profundidade através do efeito Parallax.

* Classe Background: Carrega e redimensiona três camadas independentes de cenário: Céu, Nuvens e Montanhas.

* Movimento Assíncrono: No método de desenho, as nuvens se movem a 20% da velocidade da câmera e as montanhas a 50%. Duas instâncias de cada imagem são desenhadas lado a lado com um leve ajuste de pixel para criar um ciclo de repetição infinito conforme a câmera avança.

### 6. player.py
Módulo principal de controle e física do jogador.

* Classe Player: Controla os estados de animação (parado, andando, pulando, recebendo dano), gravidade, velocidade e o sistema de vidas.

* Mecânica de Colisão: Varre os blocos do mapa separadamente nos eixos X e Y para ajustar os limites do retângulo do jogador, evitando que ele atravesse plataformas ou caia sem colisão.

* Gerenciamento de Dano (Hurt): Quando tocado por inimigos, perde vida, ganha um impulso de recuo (impacto para trás) e fica invulnerável por 60 frames. Se o jogador cair abaixo do limite inferior da tela (void), suas vidas são zeradas.

### 7. obstacle.py
Controla o comportamento dos perigos do mapa.

* Classe Obstacle: Instancia inimigos do tipo 'slime' (mais lentos) ou 'mouse' (mais rápidos).

* Movimento de Patrulha: Movem-se continuamente em uma direção. Ao colidirem com blocos específicos de barreiras invisíveis do mapa, sua direção é multiplicada por -1, fazendo-os caminhar em sentido oposto e corrigindo a posição para evitar bugs de travamento. O sprite é espelhado horizontalmente de acordo com o sentido da caminhada.

### 8. coin.py
Representa o objetivo coletável do jogo.

* Classe Coin: Cria os objetos de moedas de ouro.

* Animação Eficiente: Possui um timer interno que alterna o sprite exibido entre a visão frontal da moeda e a visão lateral a cada 15 frames, gerando um efeito visual simples e fluido de rotação.

### 9. tile.py
Construtor do ambiente físico.

* Classe Tile: Mapeia os caracteres definidos na matriz do mapa de configurações para carregar texturas específicas de terrenos (grama superior, terra inferior, blocos flutuantes horizontais e pontas de plataformas). Caso algum arquivo não seja encontrado, gera um bloco de cor sólida como padrão de segurança.

### 10. wall.py
Elemento invisível de suporte ao level design.

* Classe Wall: Retângulos sem preenchimento gráfico visível instalados no mapa. Servem primordialmente para delimitar as rotas de patrulha dos inimigos (as paredes invisíveis onde slimes e ratos colidem para inverter o sentido do movimento).

### Mecânicas do Jogo e Seleção de Personagens
O jogo oferece três heróis selecionáveis, cada um modificando atributos ou comportamentos físicos diretos no motor do jogo:

* Amarelo (Yellow): Possui a habilidade de planar. Ao segurar o comando de pulo enquanto está caindo, a gravidade aplicada cai drasticamente para 0.1, permitindo cruzar grandes vãos horizontais.

* Verde (Green): Focado em resistência. Inicia a partida com 2 vidas em vez de apenas 1 padrão dos demais personagens.

* Roxo (Purple): Focado em agilidade vertical. Dispara uma força de pulo consideravelmente maior (-20 de velocidade vertical contra -15 dos outros personagens) acompanhado de um efeito sonoro exclusivo de super pulo.

### Guia de Controles
Os controles básicos configurados na leitura de eventos e aplicados tanto no menu quanto na partida são:

* Seta para a Esquerda / Seta para a Direita: Movimentam o personagem horizontalmente pelo mapa.

* Seta para Cima / Barra de Espaço: Ativam o comando de pulo (ou planada, se o personagem for o Amarelo).

* Tecla Enter (Return ou Keypad Enter): Confirma a seleção do personagem no menu inicial.