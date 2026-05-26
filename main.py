#! /bin/python

import requests
import datetime
import argparse
from rich.table import Table
from rich.console import Console
from rich.panel import Panel

console = Console()
parser = argparse.ArgumentParser(description="""Examples:
        python main.py -n 10
""")
parser.add_argument("-n", "--num", help="Numero de las ultimas transacciones a mostrar.", type=int)
parser.add_argument("-i", "--inspect", help="Inspeccionar un hash.", type=str)
args = parser.parse_args()

def btcAnalizer(n: int):
    btc_price = requests.get("https://blockchain.info/ticker").json()["USD"]["last"]
    data = requests.get("https://blockchain.info/unconfirmed-transactions?format=json").json()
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
        hora = datetime.datetime.fromtimestamp(tx["time"]).strftime("%H:%M:%S")
        table.add_row(tx_id, f"{btc_value:.8f}", f"${usd_value:.2f}", hora)
    print("\n")
    console.print(table)

def inspect(txHash: str):
    url = "https://blockchain.info/rawtx/"
    data = requests.get(url+txHash).json()
    feebtc = float(data["fee"]) / 100000000
    status = "Confirmada" if data.get('block_height') else "No Confirmada"
    totalValue = 0
    p = ""
    for i in range(len(data['out'])):
        value = float(data['out'][i]['value'])
        p += f"Destino {i+1}: {data['out'][i].get('addr', 'Desconocido')}\nMonto enviado: {value / 100000000} BTC\n"
        totalValue+=value
    console.print(Panel(
        f"Hash: {data['hash']}\n"
        f"Comision total pagada: {feebtc:.8f} BTC\n"
        f"Estado: {status}\n"
        f"Origen: {data['inputs'][0]['prev_out']['addr']}\n",
        border_style="#1384e8"
    ))
    console.print(Panel(
        f"{p}"
        f"\nMonto total enviado: {totalValue / 100000000} BTC",
        border_style="#1384e8"
    ))

if args.num and not args.inspect:
    btcAnalizer(args.num)
elif args.inspect and not args.num:
    inspect(args.inspect)
else:
    console.print("[#FF0000][-][#FFFFFF] Argumentos invalidos.")
