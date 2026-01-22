# version basica de agente inteligente con modelo

# un agente necesita sensar (percibir) y actuar (acciones)
# sin embargo, para poderlo hacer, siempre convive en un entorno
# en este caso vamos a trabajar con una matriz
entorno = [  # 1 significa que hay polvo
	[0, 0, 0, 1],
	[1, 0, 1, 0],
	[1, 1, 0, 0],
	[0, 1, 1, 0]
]

posicion = (0, 0)
orientacion = "S"  # N es norte S es sur E es Este y O Oeste

flechas = {"N": "^", "S": "v", "E": ">", "O": "<"}

def mostrar_entorno(entorno, posicion, orientacion):
	x, y = posicion
	for i in range(len(entorno)):
		fila = ""
		for j in range(len(entorno[0])):
			if (i, j) == (y, x):
				fila += flechas.get(orientacion, "R") + " "
			elif entorno[i][j] == 1:
				fila += "* "
			else:
				fila += ". "
		print(fila)

# ejercicio de repaso, añadir la condicion para que el roomba decida cuando moverse hacia atras
def agente_v3(entorno, posicion, movimientos, orientacion):
	x, y = posicion

	# Si hay polvo
	if entorno[y][x] == 1:
		return "Aspirar", movimientos

	# Calculamos el frente según la orientación
	if orientacion == "N":
		newx, newy = x, y - 1
	elif orientacion == "S":
		newx, newy = x, y + 1
	elif orientacion == "E":
		newx, newy = x + 1, y
	else:  # O
		newx, newy = x - 1, y

	# Si puede avanzar, avanza y resetea memoria
	if 0 <= newx < len(entorno[0]) and 0 <= newy < len(entorno):
		return "Mover hacia adelante", 0

	# Si ya intentó varias veces, retrocede
	if movimientos > 2:
		return "Avanza hacia atrás", 0

	# Lógica inteligente de giro
	# Primero gira a la izquierda
	if movimientos == 0:
		return "Gira hacia la izquierda", movimientos + 1
	# Si ya giró a la izquierda y sigue bloqueado, gira a la derecha
	else:
		return "Gira hacia la derecha", movimientos + 1


def ejecutar_v3(entorno, posicion, accion, orientacion):
	x, y = posicion

	if accion == "Aspirar":
		entorno[y][x] = 0

	elif accion == "Gira hacia la izquierda":
		if orientacion == "N":
			orientacion = "O"
		elif orientacion == "O":
			orientacion = "S"
		elif orientacion == "S":
			orientacion = "E"
		else:
			orientacion = "N"

	elif accion == "Gira hacia la derecha":
		if orientacion == "N":
			orientacion = "E"
		elif orientacion == "E":
			orientacion = "S"
		elif orientacion == "S":
			orientacion = "O"
		else:
			orientacion = "N"

	elif accion == "Mover hacia adelante":
		if orientacion == "N":
			newx, newy = x, y - 1
		elif orientacion == "E":
			newx, newy = x + 1, y
		elif orientacion == "S":
			newx, newy = x, y + 1
		else:
			newx, newy = x - 1, y
		if 0 <= newx < len(entorno[0]) and 0 <= newy < len(entorno):
			x, y = newx, newy

	elif accion == "Avanza hacia atrás":
		if orientacion == "N":
			newx, newy = x, y + 1
		elif orientacion == "E":
			newx, newy = x - 1, y
		elif orientacion == "S":
			newx, newy = x, y - 1
		else:
			newx, newy = x + 1, y
		if 0 <= newx < len(entorno[0]) and 0 <= newy < len(entorno):
			x, y = newx, newy

	return entorno, (x, y), orientacion


movimientos = 0  # memoria mínima del agente

for paso in range(20):
	print(f"\nPaso: {paso}")
	mostrar_entorno(entorno, posicion, orientacion)
	accion, movimientos = agente_v3(entorno, posicion, movimientos, orientacion)
	print("Accion:", accion)
	entorno, posicion, orientacion = ejecutar_v3(entorno, posicion, accion, orientacion)
