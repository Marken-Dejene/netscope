
import json
import typer

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

from netscope.analyzer import analyze_pcap

app = typer.Typer(
    name="netscope",
    help="NETSCOPE - Network Analysis & Intelligence Tool"
)

console = Console()


@app.command()
def analyze(
    file: str = typer.Argument(
        ...,
        help="Path to a PCAP or PCAPNG file"
    ),
    output: str = typer.Option(
        None,
        "--output",
        "-o",
        help="Export results as JSON"
    ),
):
    """Analyze a saved network packet capture."""

    try:
        result = analyze_pcap(file)

        console.print(
            Panel.fit(
                "[bold cyan]NETSCOPE NETWORK ANALYSIS[/bold cyan]",
                border_style="cyan"
            )
        )

        console.print(f"Total packets: {result['total_packets']}")
        console.print(f"Total traffic: {result['total_bytes']:,} bytes")

        table = Table(title="Protocol Distribution")
        table.add_column("Protocol", style="cyan")
        table.add_column("Packets", justify="right")

        for protocol, count in result["protocols"].items():
            table.add_row(protocol, str(count))

        console.print(table)

        hosts = Table(title="Top Source IP Addresses")
        hosts.add_column("IP Address")
        hosts.add_column("Packets", justify="right")

        for ip, count in result["top_sources"].items():
            hosts.add_row(ip, str(count))

        console.print(hosts)

        if output:
            with open(output, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=4)

            console.print(f"[green]Report saved: {output}[/green]")

    except FileNotFoundError:
        console.print("[red]Error: PCAP file not found.[/red]")
        raise typer.Exit(1)

    except Exception as error:
        console.print(f"[red]Analysis failed: {error}[/red]")
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
