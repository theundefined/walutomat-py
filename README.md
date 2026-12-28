# walutomat-py

A Python library for the Walutomat.pl API.

## Installation

```bash
pip install walutomat-py
```

## Usage

Public exchange rates need no API key:

```python
from walutomat_py import WalutomatClient

rate = WalutomatClient.get_public_rate("EUR_PLN")
print(rate["buyRate"], rate["sellRate"])
```

Wallet balances need an API key, and wallet history also needs requests signed with your RSA private key
(unencrypted PEM file; upload the public key in the Walutomat user panel,
see the [API documentation](https://api.walutomat.pl/v2.0.0/)):

```python
from walutomat_py import WalutomatAPIError, WalutomatClient

client = WalutomatClient(
    api_key="YOUR_API_KEY",
    private_key_path="/path/to/private.key",  # only needed for signed requests
    sandbox=False,  # True uses api.walutomat.dev
    timeout=10.0,  # seconds
)

try:
    for balance in client.get_balances():
        print(balance["currency"], balance["balanceAvailable"])

    history = client.get_history(
        date_from="2025-01-01T00:00:00Z",
        currencies=["EUR", "PLN"],
        item_limit=50,
        sort_order="ASC",
    )
    for item in history:
        print(item["ts"], item["operationType"], item["operationAmount"])
except WalutomatAPIError as error:
    print(error, error.errors)
```

`get_history` returns one page of results. To read the next one, pass the last `historyItemId` as `continue_from`.
More scripts are in [`examples/`](examples/).

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## License

This project is licensed under the MIT License.
