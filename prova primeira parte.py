import cv2
import matplotlib.pyplot as plt

# Carregar a imagem (substitua pelo caminho da sua imagem)
# É recomendável carregar em escala de cinza para o filtro Sobel funcionar melhor
img = cv2.imread("primeira_prova\provanicolas.jpeg", cv2.IMREAD_GRAYSCALE)

# Aplicar os Filtros
# Filtro de Média
img_media_5x5 = cv2.blur(img, (5, 5))
img_media_3x3 = cv2.blur(img, (3, 3))
# Filtro de Mediana
img_mediana_5x5 = cv2.medianBlur(img, 5)
img_mediana_3x3 = cv2.medianBlur(img, 3)

# Filtro de Sobel
sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3) # Bordas verticais
sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3) # Bordas horizontais
img_sobel = cv2.magnitude(sobelx, sobely)          # Magnitude das bordas

# Visualizar tudo lado a lado na tela:
titulos = ['Original', 'Média (3x3)', 'Média (5x5)', 'Mediana (3x3)', 'Mediana (5x5)', 'Sobel']
imagens = [img, img_media_3x3, img_media_5x5, img_mediana_3x3, img_mediana_5x5, img_sobel]


for i in range(6):
    plt.subplot(3, 3, i+1)
    plt.imshow(imagens[i], cmap='gray')
    plt.title(titulos[i])
    plt.xticks([]), plt.yticks([])
plt.show()