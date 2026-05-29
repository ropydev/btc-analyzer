# BTC Analizer

BTC Analizer es una herramienta en **Python** que permite consultar y analizar las últimas transacciones no confirmadas de la red **Bitcoin** usando la API pública de [Blockchain.com](https://www.blockchain.com/).

---

<img width="1059" height="474" alt="screenshot" src="https://github.com/user-attachments/assets/5c1d7c46-7141-40ee-9933-1d6d533e3a77" />


## Características
- Obtiene las últimas transacciones de BTC en tiempo real.
- Muestra:
  - **Hash de la transacción**
  - **Cantidad en BTC**
  - **Valor en USD**
  - **Hora de la transacción**
- Presentación de resultados en una **tabla estética**.
- Compatible con **Linux y cualquier entorno con Python 3**.

---

## Instalación y Uso

```bash
git clone https://github.com/bellcodev/btc-analizer.git
cd btc-analizer
pip install -r requirements.txt
python main.py -n 20
```
