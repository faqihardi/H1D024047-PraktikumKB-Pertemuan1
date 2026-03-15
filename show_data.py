from rich.console import Console
from rich.table import Table

def show_ownerships(ownerships):
    """
    function to display weapon owner table data.
    """
    
    table = Table(title="\nOwnerships List")
    console = Console()

    table.add_column("No.", justify="center", style="cyan")
    table.add_column("Name", justify="left", style="green")
    table.add_column("Age", justify="center", style="cyan")
    table.add_column("Country", justify="Left", style="yellow")
    table.add_column("Weapon Code", justify="center", style="cyan")
    table.add_column("Weapon Name", justify="center", style="purple")
    table.add_column("Purchase Price", justify="center", style="cyan")
    table.add_column("Certificate ID", justify="center", style="green")
    table.add_column("Signature", justify="center", style="red")

    no = 1
    for owner in ownerships:
        table.add_row(str(no),
                      owner["name"],
                      str(owner["age"]),
                      owner["country"],
                      owner["weapon_code"],
                      owner["weapon_name"],
                      str(owner["purchase_price"]),
                      owner["certificate_id"],
                      owner["signature"])
        no = no + 1
    
    console.print(table)

def show_weapons(weapons, category):
    """
    function to display weapon based on category.
    """
    
    table = Table(title=f"\n{category.title()} List")
    console = Console()

    # Define the columns for the table
    table.add_column("Code", justify="center", style="cyan")
    table.add_column("Name", justify="left", style="bright_green")
    table.add_column("Category", justify="center", style="bright_yellow")
    table.add_column("Type", justify="center", style="purple")
    table.add_column("Price", justify="center", style="sandy_brown")
    table.add_column("Damage", justify="center", style="bold red")
    table.add_column("Weight", justify="center", style="bold blue3")
    table.add_column("Stock", justify="center", style="cyan")


    for weapon in weapons:
        table.add_row(weapon["code"],
                      weapon["name"],
                      weapon["category"],
                      weapon["type"],
                      str(weapon["price"]),
                      str(weapon["damage"]),
                      str(weapon["weight"]),
                      str(weapon["stock"]))

    console.print(table)