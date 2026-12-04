#!/bin/bash
# Baixa as 3 narrações, corta a palavra de sobra, cola as falas e confere no Whisper.
set -e
cd "$(dirname "$0")/.."
G=cozinha479/cortar_guarda.py
proc() { # projeto url sobra texto
  p=$1; mkdir -p $p/vozes
  curl -s -o $p/vozes/take1.mp3 "$2"
  python $G $p/vozes/take1.mp3 $p/vozes/sem_guarda.wav "$3"
  (cd $p && python comum/colar_junto.py vozes/sem_guarda.wav "$4" && echo "== $p" && python comum/conferir_voz.py)
}
proc cozinha479-fds-fome "$U1" Valeu "Fim de semana em Tramandaí pede xis gaúcho de verdade! Pão doce tostado na chapa, cento e cinquenta gramas de recheio, ovo, queijo, milho, ervilha e maionese caseira. É hambúrguer, frango ou calabresa, recheado até a borda. Sábado e domingo, das onze às três e das seis à meia-noite, na Cozinha quatro sete nove. Pede pelo link!"
proc cozinha479-rastreio "$U2" Beijo "Sábado em casa? Olha o que acontece quando você pede na Cozinha quatro sete nove. Pedido confirmado, e o recheio já vai direto pra chapa, junto com o ovo. Pão doce tostado, alface, maionese caseira, e fecha o xis. Embala bem quentinho e sai pra entrega. Quando você vê, chegou! Abre o papel, e é xis gaúcho recheado até a borda. Todo dia, das onze às três e das seis à meia-noite. Pede pelo link!"
proc cozinha479-ficha "$U3" Beijo "O que faz o xis da Cozinha quatro sete nove ser diferente? Primeiro, o pão doce, tostado na chapa. Segundo, cento e cinquenta gramas de recheio: hambúrguer, frango ou calabresa. Terceiro, ovo, queijo, milho e ervilha em todo xis. Quarto, a maionese é caseira. E quinto, vem recheado até a borda, do jeito gaúcho. Todo dia, das onze às três e das seis à meia-noite. Pede pelo link!"
