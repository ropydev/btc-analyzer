<p align="center"><a><img title="Built With Love" src="https://forthebadge.com/images/badges/built-with-love.svg"> </a>

<p align="center">
    <img src="res/bitcoin.png" width="250px" hight="50px">
</p>

# BTC Analizer

<p align="center">
<a href="https://github.com/bhikandeshmukh"><img title="Open Source" src="https://img.shields.io/badge/Open%20Source-%E2%99%A5-red" ></a>
 <a href="https://github.com/bellcodev/"><img title="Stars" src="https://img.shields.io/github/stars/bellcodev/btc-analizer?style=social" ></a>
</p>

**BTC Analizer** es una herramienta de consola creada en **Python** ideal para analizar bitcoin confiablemente y con informacion actual. Cuenta con multiples funciones aparte de ser muy facil e intuitiva de usar es bastante atractiva visualmente, cuenta con colores, tablas, paneles y de mas cosas utilizando ASCII Art para hacerla mas atractiva aun siendo en consola. Cuenta con varias funciones indispensables para analizar **Bitcoin** utilizando distintas **APIs** de distintos proveedores (ninguna necesita API Key hasta el momento y son gratuitas). La tool tiene un manejo de errores bastante preciso para que el programa no se caiga con errores de conexion, proxy o algun error inesperado.

## Requires

```
python3
requests==2.33.1
datetime
argparse
rich==15.0.0
plotext==5.3.2
os
```

## APIs

Ultimo precio de **Bitcoin**

```
https://blockchain.info/ticker
```

Ultimas transacciones

```
https://blockchain.info/unconfirmed-transactions?format=json
```

Inspeccionar Hash de Transaccion

```
https://blockchain.info/rawtx/{hash}
```

Ultimos precios de **Bitcoin**

```
https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency={coin}&days={n}
```

Precio de **Bitcoin** dia exacto

```
https://api.coingecko.com/api/v3/coins/bitcoin/history?date={date}&localization=false
```

## Funciones

### Ultimas **Transacciones**

<p align="center">
    <img src="res/btcAnalizer.png" width="750px" hight="250px">
</p>

La herramienta permite ver las ultimas N transacciones de la red de **Bitcoin**<br>

Muestra:

- **Hash** de la transaccion realizada
- Cantidad de **Bitcoins** enviada
- El equivalente a esas **Bitcoins** en **USD**
- **Hora** de la transaccion

Uso:

```bash
$ python btc_analizer.py -n 20
$ python btc_analizer.py --num 20
```

Para ello se usa el argumento **-n** o **--num** y seguido de el un numero del _0_ al _100_ que serian las transacciones a mostrar

### **Inspeccion** de Hash

<p align="center">
    <img src="res/inspect.png" width="750px" hight="350px">
</p>

Esta funcion permite ver informacion relevante sobre un hash de transaccion

Muestra:

- **Hash** de la transaccion
- **Comision** cobrada por la plataforma
- Si ya fue **confirmada** o no
- **Origen** de donde vino
- Cuantos **destinos** tuvo la transaccion y cuantas **Bitcoin** recibio cada uno
- **Monto** total enviado en **Bitcoin**

Uso:

```bash
$ python btc_analizer.py -i a1b2c3d4e5f6g7h8
$ python btc_analizer.py --inspect
```

Para ello se usa el argumento **-i** o **--inspect** y seguido de el, el hash de la transaccion a inspecionar

### Grafica de precios

<p align="center">
    <img src="res/graphic.png" width="750px" hight="350px">
</p>

Esta funcion permite ver una grafica en consola sobre los precios de **Bitcoin** los ultimos N dias

Uso:

```bash
$ python btc_analizer.py -g 30
$ python btc_analizer.py --graphic 30
```

Para ello se usa el argumento **-g** o **--graphic** y seguido de el un numero que serian los ultimos N dias

### Estadisticas

<p align="center">
    <img src="res/stats.png" width="750px" hight="350px">
</p>

Esta funcion mestra una tabla con los ultimos precios de **Bitcoin** en la moneda deseada y su porciento de subida con respecto al dia anterior

Uso:

```bash
$ python btc_analizer.py -s usd
$ python btc_analizer.py --stats usd
```

Para ello se usa el argumento **-s** o **--stats** y seguido de el la moneda en la que mostrar el cambio, hay disponibles mas de 60 monedas entre las que se encuentran otras **Criptomonedas** y **Monedas** de paises como _USD_, _EUR_, _MXN_, _ARS_ etc...

### Todas las opciones

```bash
$ python btc_analizer.py [-n NUM] [-i HASH] [-g NUM] [-s COIN]
```

### Estructura

```
.
├── btc_analizer.py      # Archivo principal
├── coins.txt            # Archivo necesario para stats()
├── LICENSE              # License del repositorio (MIT)
├── README.md            # README del repositorio
├── requirements.txt     # Dependencias necesarias para el programa
└── res                  # Directorio con imagenes de ejemplos reales
    ├── bitcoin.png      # Imagen decorativa
    ├── btcAnalizer.png  # Imagen ejemplo de la funcion btcAnalizer()
    ├── graphic.png      # Imagen ejemplo de la funcion btcGraphic()
    ├── inspect.png      # Imagen ejemplo de la funcion inspect()
    └── stats.png        # Imagen ejemplo de la funcion stats()

2 directorios, 10 archivos
```
Es estrictamente necesario el archivo coins.txt para el correcto funcionamiento de stats()

## Instalacion

```bash
$ git clone https://github.com/bellcodev/btc-analizer.git
$ cd btc-analizer
$ pip install -r requirements.txt
```

**Se instala automaticamente** ejecutando esos comandos los cuales clonan el repo en la carpeta actual, entran a la carpeta del repo e instalan las dependencias necesarias

<p align="center">
<h4 align="center">♨️ FOLLOW ♨️<h4 align="center">
<a href="https://www.instagram.com/whoisronystar/"><img title="Instagram" src="https://img.shields.io/badge/instagram-%23E4405F.svg?&style=for-the-badge&logo=instagram&logoColor=white"></a>
<a href="https://t.me/bellcodev"><img title="Telegram" src="https://img.shields.io/badge/Telegram-blue?style=for-the-badge&logo=Telegram"></a>
</p>
