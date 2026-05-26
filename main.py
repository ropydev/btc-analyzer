#! /bin/python

import requests
import datetime
import argparse

parser = argparse.ArgumentParser(description="""Examples:
        python main.py -n 10
""")
parser.add_argument("-n", "--num", help="Numero de las ultimas transacciones a mostrar.", type=int, required=True)
args = parser.parse_args()

def btcAnalizer():
    btc_price = requests.get("https://blockchain.info/ticker").json()["USD"]["last"]
    data = requests.get("https://blockchain.info/unconfirmed-transactions?format=json").json()
    txs = data["txs"][:args.num]
    rows = []
    for tx in txs:
        tx_id = tx["hash"]
        btc_value = tx["out"][0]["value"] / 100000000
        usd_value = round(btc_value * btc_price, 2)
        hora = datetime.datetime.fromtimestamp(tx["time"]).strftime("%H:%M:%S")
        rows.append([tx_id, f"{btc_value:.8f}", f"{usd_value:.2f}", hora])

    col_widths = [max(len(r[i]) for r in rows + [["HASH","BTC","USD","HORA"]]) for i in range(4)]
    border = "+" + "+".join("-"*(w+2) for w in col_widths) + "+"
    table = [border]
    header = "| " + " | ".join([
        "HASH".ljust(col_widths[0]),
        "BTC".ljust(col_widths[1]),
        "USD".ljust(col_widths[2]),
        "HORA".ljust(col_widths[3])
    ]) + " |"
    table.append(header)
    table.append(border)
    for r in rows:
        row = "| " + " | ".join(r[i].ljust(col_widths[i]) for i in range(4)) + " |"
        table.append(row)
    table.append(border)
    return "\n".join(table)

if args.num:
    print(btcAnalizer())
