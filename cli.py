import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import print as rprint
from typing import Optional

from bot.client import get_binance_client
from bot.orders import place_order
from bot.validators import validate_symbol, validate_positive_float
from bot.logging_config import logger

app = typer.Typer(help="Binance Futures Testnet Trading Bot CLI")
console = Console()

def display_order_request(order: dict):
    """Displays a formatted table summarizing the outgoing order request."""
    table = Table(title="Order Request Summary", show_header=True, header_style="bold yellow")

    table.add_column("Field", style="cyan")
    table.add_column("Value", style="magenta")

    for field, value in order.items():
        table.add_row(field, str(value))

    console.print(table)
    logger.info(f"Order request summary: {order}")

def display_order_success(response: dict):
    """Displays a formatted table of the successful order response using rich."""
    table = Table(title="Order Placement Successful", show_header=True, header_style="bold green")
    
    table.add_column("Field", style="cyan")
    table.add_column("Value", style="magenta")
    
    # Extract relevant fields
    fields_to_display = ['orderId', 'symbol', 'status', 'clientOrderId', 'type', 'side', 'origQty', 'executedQty', 'avgPrice']
    
    for field in fields_to_display:
        if field in response:
            table.add_row(field, str(response[field]))
            
    console.print(table)
    console.print(f"[bold green]Success:[/bold green] Order {response.get('orderId')} placed with status '{response.get('status')}'.")
    logger.info(f"Displayed successful order output for orderId: {response.get('orderId')}")

def display_error(message: str):
    """Displays an error message using a rich panel."""
    error_panel = Panel(message, title="Error", style="bold red", border_style="red")
    console.print(error_panel)
    console.print("[bold red]Failed:[/bold red] Order was not placed.")

@app.command()
def market(
    symbol: str = typer.Argument(..., help="Trading pair symbol, e.g., BTCUSDT"),
    side: str = typer.Argument(..., help="Order side: BUY or SELL"),
    quantity: float = typer.Argument(..., help="Quantity to trade")
):
    """
    Place a MARKET order.
    """
    try:
        symbol = validate_symbol(symbol)
        side = side.strip().upper()
        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")
        quantity = validate_positive_float(quantity, "Quantity")

        display_order_request({
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "quantity": quantity,
        })

        client = get_binance_client()
        response = place_order(client, symbol, side, 'MARKET', quantity)
        display_order_success(response)
        
    except Exception as e:
        display_error(str(e))


@app.command()
def limit(
    symbol: str = typer.Argument(..., help="Trading pair symbol, e.g., BTCUSDT"),
    side: str = typer.Argument(..., help="Order side: BUY or SELL"),
    quantity: float = typer.Argument(..., help="Quantity to trade"),
    price: float = typer.Argument(..., help="Limit price")
):
    """
    Place a LIMIT order.
    """
    try:
        symbol = validate_symbol(symbol)
        side = side.strip().upper()
        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")
        quantity = validate_positive_float(quantity, "Quantity")
        price = validate_positive_float(price, "Price")

        display_order_request({
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "quantity": quantity,
            "price": price,
            "timeInForce": "GTC",
        })

        client = get_binance_client()
        response = place_order(client, symbol, side, 'LIMIT', quantity, price=price)
        display_order_success(response)
        
    except Exception as e:
        display_error(str(e))

@app.command()
def stop_market(
    symbol: str = typer.Argument(..., help="Trading pair symbol, e.g., BTCUSDT"),
    side: str = typer.Argument(..., help="Order side: BUY or SELL"),
    quantity: float = typer.Argument(..., help="Quantity to trade"),
    stop_price: float = typer.Argument(..., help="Stop price to trigger market order")
):
    """
    Place a STOP_MARKET order.
    """
    try:
        symbol = validate_symbol(symbol)
        side = side.strip().upper()
        if side not in ["BUY", "SELL"]:
            raise ValueError("Side must be BUY or SELL")
        quantity = validate_positive_float(quantity, "Quantity")
        stop_price = validate_positive_float(stop_price, "Stop Price")

        display_order_request({
            "symbol": symbol,
            "side": side,
            "type": "STOP_MARKET",
            "quantity": quantity,
            "stopPrice": stop_price,
        })

        client = get_binance_client()
        response = place_order(client, symbol, side, 'STOP_MARKET', quantity, stop_price=stop_price)
        display_order_success(response)
        
    except Exception as e:
        display_error(str(e))

if __name__ == "__main__":
    app()
