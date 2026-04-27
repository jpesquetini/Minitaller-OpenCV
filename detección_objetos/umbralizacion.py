import cv2

# Leer la imagen
image = cv2.imread("./objects/object1.png")
cv2.imshow("Imagen original", image)

# Pasar a escala de grises y aplicar un ligero suavizado
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("gray", gray)

gblur = cv2.GaussianBlur(gray, (5, 5), 0)
cv2.imshow("gblur", gblur)

# Aplicar umbralización simple
_, binary = cv2.threshold(gblur, 180, 255, cv2.THRESH_BINARY)
cv2.imshow("binary", binary)

_, binary_inv = cv2.threshold(gblur, 180, 255, cv2.THRESH_BINARY_INV)
cv2.imshow("binary_inv", binary_inv)

cv2.waitKey(0)
cv2.destroyAllWindows()