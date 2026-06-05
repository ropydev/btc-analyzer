#!/bin/python

# Author: Ronald Bello(bellcodev)
# built with love

# Este es el archivo principal, el que lleva
# toda la logica de funcionamiento al igual
# que el manejo de errores preciso.
# Tener dos archivos mejora el funcionamiento,
# legibilidad y mas facil para el desarrollador
# seguir mejorandolo

from btc_analizer import parseArgs, btcAnalizer, inspect, btcGraphic, stats, console, errorHandler, redColor, whiteColor

def main():
    try:
        args = parseArgs()
        if args.num and all(not i for i in (args.stats, args.inspect, args.graphic)):
            btcAnalizer(args.num)
        elif args.inspect and all(not i for i in (args.num, args.stats, args.graphic)):
            inspect(args.inspect)
        elif args.graphic and all(not i for i in (args.num, args.inspect, args.stats)):
            btcGraphic(args.graphic)
        elif args.stats and all(not i for i in (args.num, args.inspect, args.graphic)):
            stats(args.stats)
        else:
            console.print(
                redColor
                + "[-]"
                + whiteColor
                + " Argumentos invalidos. Ej: -n <int>      -i <hash>      -g <int>"
            )
    except KeyboardInterrupt:
        console.print(
            "\n\n" + redColor + "Programa Interrumpido por el usuario." + whiteColor
        )
    except Exception as e:
        errorHandler(e)

if __name__ == "__main__":
    main()
