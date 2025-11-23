import subprocess
from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn
from rich.live import Live
from rich.table import Table
import time
console = Console()

def get_cpu_temperature():
    unfomratted_temp = subprocess.run(["sensors"], capture_output=True, text=True)
    formatted_temp = [line for line in unfomratted_temp.stdout.splitlines() if "Tctl:" in line]
    unfomratted_result = formatted_temp[0] if formatted_temp else "No temperature data found."
    number_only = "".join(c for c in unfomratted_result if c.isdigit() or c == ".")
    result = float(number_only)
    return result

def create_progress(temp):
    progress = Progress(
        TextColumn("[bold blue]CPU Temp:[/bold blue] {task.completed}°C"),
        BarColumn(bar_width=40, complete_style="green"),
        console=console,
        transient=True,
    )
    task = progress.add_task("", total=95, completed=temp)

    if temp < 60:
        progress.columns[1].complete_style = "green"
    elif temp < 80:
        progress.columns[1].complete_style = "yellow"
    else:
        progress.columns[1].complete_style = "red"

    return progress, task

with Live(refresh_per_second=4) as live:
    while True:
        temp = get_cpu_temperature()
        progress, task = create_progress(temp)
        live.update(progress)
        time.sleep(0.5)