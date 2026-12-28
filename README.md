# Acima

Site conceitual de trilhas e acampamentos na montanha, em que as nuvens fazem parte da navegação.

**Ver no ar:** https://vinisvinig.github.io/acima-trilhas/

![Abertura do site](previews/hero-computador.png)

## O que tem de especial

- **Nuvens vivas:** fotos reais de nuvens recortadas e animadas em WebGL. Elas andam, se desmancham e abrem caminho quando o cursor passa.
- **A rolagem é a subida:** a página atravessa a camada de nuvens e chega ao acampamento, onde anoitece e a barraca acende.
- **Botão com nuvem:** ela cresce no hover, passa por cima e troca o texto. No clique, cobre a tela inteira e abre na seção seguinte.
- **Um dia na subida:** arraste o caminhante do café ao cume e veja hora, altitude e cor do céu mudarem.
- **Mochila:** monte a sua e acompanhe o peso.

## Como foi feito

HTML, CSS e JavaScript puros, sem framework. O `index.html` já traz tudo embutido.
Para editar, mexa em `fonte/index.src.html` e rode `python3 fonte/build.py`.

Respeita quem prefere menos movimento (`prefers-reduced-motion`).

Projeto de portfólio: marca, roteiros e valores são de demonstração. Fotos: [Pexels](https://www.pexels.com).
