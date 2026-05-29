#! /bin/python

import requests
from datetime import datetime, date, timedelta
import argparse
from rich.table import Table
from rich.console import Console
from rich.panel import Panel
import plotext as plt

console = Console()


def parseArgs():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument(
        "-n", "--num", help="Numero de las ultimas transacciones a mostrar.", type=int
    )
    parser.add_argument("-i", "--inspect", help="Inspeccionar un hash.", type=str)
    parser.add_argument(
        "-g",
        "--graphic",
        help="Muestra una grafica del precio del bitcoin en consola.",
        type=str,
    )
    parser.add_argument("-s", "--stats", help="Estadisticas de Bitcoin", type=str)
    return parser.parse_args()


def btcAnalizer(n: int):
    btc_price = requests.get("https://blockchain.info/ticker").json()["USD"]["last"]
    data = requests.get(
        "https://blockchain.info/unconfirmed-transactions?format=json"
    ).json()
    txs = data["txs"][:n]
    table = Table(title="Transacciones BTC")
    table.add_column("HASH", style="#0015FF")
    table.add_column("BTC", style="#F7931A")
    table.add_column("USD", style="#00A86B")
    table.add_column("HORA", style="#FFFFFF")
    for tx in txs:
        tx_id = tx["hash"]
        btc_value = tx["out"][0]["value"] / 100000000
        usd_value = round(btc_value * btc_price, 2)
        hora = datetime.fromtimestamp(tx["time"]).strftime("%H:%M:%S")
        table.add_row(tx_id, f"{btc_value:.8f}", f"${usd_value:.2f}", hora)
    print("\n")
    console.print(table)


def inspect(txHash: str):
    url = "https://blockchain.info/rawtx/"
    data = requests.get(url + txHash).json()
    feebtc = float(data["fee"]) / 100000000
    status = "Confirmada" if data.get("block_height") else "No Confirmada"
    totalValue = 0
    p = ""
    for i in range(len(data["out"])):
        value = float(data["out"][i]["value"])
        p += f"Destino {i+1}: {data['out'][i].get('addr', 'Desconocido')}\nMonto enviado: {value / 100000000} BTC\n"
        totalValue += value
    console.print(
        Panel(
            f"Hash: {data['hash']}\n"
            f"Comision total pagada: {feebtc:.8f} BTC\n"
            f"Estado: {status}\n"
            f"Origen: {data['inputs'][0]['prev_out'].get('addr', 'Desconocido')}\n",
            border_style="#1384e8",
        )
    )
    console.print(
        Panel(
            f"{p}" f"\nMonto total enviado: {totalValue / 100000000} BTC",
            border_style="#1384e8",
        )
    )


def btcGraphic(n: str):
    url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
    params = {"vs_currency": "usd", "days": n}
    data = requests.get(url, params=params).json()
    prices = data["prices"]
    today = date.today()
    days = [(today - timedelta(days=i)) for i in range(int(n))]
    dates = []
    for d in reversed(days):
        dates += [d.strftime("%d/%m/%Y")]
    values = [p[1] for p in prices]
    plt.plot(dates, values)
    plt.title(f"BTC últimos {n} días")
    plt.show()


def stats(coin: str):
    R = "[#FF0000]"
    G = "[#11ff00]"
    W = "[#FFFFFF]"
    coins = []
    with open("coins.txt", "r") as f:
        coins = f.readlines()
    coinsref = []
    for c in coins:
        coinsref.append(c.replace("\n", ""))
    if coin.lower() in coinsref:
        table = Table(title="BTC Stats")
        table.add_column("Dia")
        table.add_column("Precio en " + coin.upper())
        table.add_column("")
        days = []
        prices = []
        for i in range(8):
            date = datetime.today() - timedelta(days=i)
            datestr = date.strftime("%d-%m-%Y")
            url = "https://api.coingecko.com/api/v3/coins/bitcoin/history"
            params = {"date": datestr, "localization": "false"}
            data = requests.get(url, params=params).json()
            price = data["market_data"]["current_price"][f"{coin.lower()}"]
            days.append(datestr)
            prices.append(price)
        for i in range(len(days) - 1):
            diff_pct = ((prices[i] - prices[i + 1]) / prices[i + 1]) * 100
            table.add_row(
                days[i],
                f"{prices[i]:,.2f}",
                f"{R+str(diff_pct) if float(diff_pct) < 0 else G+'+'+str(diff_pct)}%{W}",
            )
        console.print(table)
    else:
        console.print(
            "[#FF0000][-][#FFFFFF] Moneda inválida. Opciones: " + " ".join(coinsref)
        )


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
            "[#FF0000][-][#FFFFFF] Argumentos invalidos. Ej: -n <int>      -i <hash>      -g <int>"
        )
except requests.exceptions.ConnectionError:
    console.print(
        "[#FF0000][-][#FFFFFF] Fallo de conexion, revisa tu conexion a internet y si tienes acceso a la web."
    )
except requests.exceptions.ConnectTimeout:
    console.print("[#FF0000][-][#FFFFFF] Tiempo de conexion vencido.")
except requests.exceptions.ProxyError:
    console.print("[#FF0000][-][#FFFFFF] Error con el Proxy.")
except requests.exceptions.SSLError:
    console.print("[#FF0000][-][#FFFFFF] Fallo de conexion segura.")
except requests.exceptions.Timeout:
    console.print(
        "[#FF0000][-][#FFFFFF] Tiempo de espera terminado, revise su conexion."
    )
except KeyboardInterrupt:
    console.print("\n\n[#676af6]Programa Interrumpido por el usuario[#FFFFFF]")
