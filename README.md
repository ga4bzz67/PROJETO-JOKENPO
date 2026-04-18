# PROJETO JOKENPÔ

Projeto desenvolvido para a disciplina de Raciocínio Algorítmico com o objetivo de criar um jogo de Jokenpô utilizando Python.

## MODOS DE JOGO

O jogo tem diferentes modos de jogo, sendo eles:
- Player vs Player
- Player vs Computador
- Computador vs Computador

## REGRAS DO JOGO

As regras do jogo são as mesmas do jokenpô clássico:
- Pedra vence tesoura
- Tesoura vence papel
- Papel vence pedra
- Se ambos escolherem o mesmo, empate

## FLUXO DO JOGO

### Menu e escolha do modo
Ao iniciar o jogo, é exibido o menu principal apresentando os modos de jogo junto com a solicitação para o usuário escolher uma opção.

![Menu](prints/menu.png)

---
### Modo Player vs Player
Caso o usuário escolha o modo Player vs Player, os jogadores podem escolher seus nomes.

![Nickname](prints/nickpvp.png)

---
### Escolha das jogadas
Após escolherem seus nomes, os jogadores inserem suas jogadas (Pedra, Tesoura ou Papel).

![JogadaPvP](prints/jogadaspvp.png)

Para evitar trapaça, a jogada do Player 1 não é mostrada para o Player 2

![JogadaPvP](prints/jogadaspvp2.png)

---
### Resultado
Após ambos os jogadores terem realizado suas jogadas, o sistema as compara, mostra o que cada um escolheu e informa o resultado da rodada e o placar. Em seguida, o usuário pode escolher entre continuar jogando ou encerrar a partida.

![ResultadoPvP](prints/resultadopvp.png)

---
### Modo Player vs CPU
Se o usuário escolher o modo Player vs CPU, ele informa seu nome e escolhe sua jogada (Pedra, Tesoura ou Papel).

![PlayervsCpu](prints/pvc.png)

---
### Escolha da CPU
Após o usuário fazer sua jogada, a CPU realiza a jogada de forma aleatória e automática. Em seguida, o sistema exibe o resultado da rodada, atualiza o placar e apresenta a opção de continuar ou encerrar a partida.

![JogadaCPU](prints/cpujogada.png)

---
### Modo CPU vs CPU
Por fim, caso o usuário escolha o modo CPU vs CPU, não é necessário definir um nome e ambas as CPUs realizam suas jogadas automaticamente. Em seguida, o sistema exibe o resultado da rodada, atualiza o placar e apresenta a opção de continuar ou encerrar a partida.

![CpuvsCpu](prints/cpuxcpu.png)

---
### Continuar ou Sair
Após cada rodada, o sistema solicita ao usuário entre:
- Continuar
- Sair

Se o usuário escolhe continuar, o sistema cria uma nova rodada e segue normalmente o fluxo do jogo conforme o modo de jogo que já estava. Caso o usuário informe que quer sair, o sistema informa que jogo acabou, mostra o placar final e exibe um agradecimento com os créditos do jogo.

![ContinuarouSair](prints/continuarsair.png)

---
## INTEGRANTES DA EQUIPE
- Gabriel Leonel
- Gabriel Bachmann

