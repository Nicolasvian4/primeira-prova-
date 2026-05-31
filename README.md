# primeira-prova-
<img width="635" height="356" alt="provanicolas resultado" src="https://github.com/user-attachments/assets/691d26de-f02c-48fe-b06f-d1c0d054e33a" />


A) Como a imagem original mudou após a aplicação de cada filtro?

Após a aplicação do filtro de média, a imagem ficou mais suavizada e com menos detalhes, pois o filtro realiza uma média dos pixels vizinhos. Isso reduz ruídos, porém pode deixar a imagem um pouco borrada.
O filtro de mediana também suavizou a imagem, mas preservou melhor as bordas em comparação ao filtro de média. Esse filtro substitui o valor do pixel pela mediana dos pixels vizinhos, sendo muito eficiente para remover ruídos sem perder tantos detalhes.
Já o filtro de Sobel destacou principalmente as bordas e contornos da imagem. Em vez de suavizar, ele identifica variações bruscas de intensidade, evidenciando linhas e limites dos objetos presentes na imagem.

B) Qual filtro foi mais eficaz para suavizar a imagem?

O filtro de média foi o que apresentou maior suavização da imagem, principalmente utilizando a máscara 5x5. Entretanto, ele também removeu mais detalhes e deixou a imagem mais borrada.
O filtro de mediana também suavizou a imagem de forma eficiente, mas preservando melhor os contornos e detalhes importantes.

C) E qual foi mais eficaz para destacar as bordas?

O filtro de Sobel foi o mais eficaz para destacar as bordas. Ele detecta mudanças de intensidade entre os pixels, evidenciando contornos e linhas presentes na imagem.

D) Quais situações podem exigir o uso de cada tipo de filtro em um projeto real?

O filtro de média pode ser utilizado em situações onde é necessário reduzir pequenas variações e suavizar a imagem, como em pré-processamento simples de imagens.
O filtro de mediana é muito utilizado para remover ruídos do tipo “sal e pimenta”, comuns em imagens digitais e câmeras, mantendo melhor as bordas da imagem.
O filtro de Sobel é bastante utilizado em sistemas de visão computacional, reconhecimento de objetos, detecção de contornos, leitura de placas, análise médica e outras aplicações que necessitam identificar bordas e formas presentes na imagem.
