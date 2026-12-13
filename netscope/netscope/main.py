
import json
import typer

from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from netscope.analyzer import analyze_pcap

app = typer.Typer(
    name="netscope",
    help="NETSCOPE - Network Analysis & Intelligence Tool",
    no_args_is_help=True
)

console = Console()


@app.command()
def version():
    """Display NETSCOPE version."""
    console.print("[bold cyan]NETSCOPE v0.1.0[/bold cyan]")


@app.command()
def status():
    """Check application status."""
    console.print(
        Panel(
            "[bold green]NETSCOPE is running![/bold green]",
            title="System Status"
        )
    )


@app.command()
def analyze(
    file: Path = typer.Argument(
        ...,
        exists=True,
        readable=True,
        help="Path to a PCAP or PCAPNG file"
    ),
    output: str = typer.Option(
        None,
        "--output",
        "-o",
        help="Export analysis as JSON"
    ),
):
    """Analyze a saved packet capture."""

    try:
        result = analyze_pcap(str(file))

        console.print(
            Panel(
                "[bold cyan]NETSCOPE NETWORK ANALYSIS[/bold cyan]",
                border_style="cyan"
            )
        )

        console.print(f"File: {file}")
        console.print(f"Total packets: {result['total_packets']}")
        console.print(f"Total traffic: {result['total_bytes']:,} bytes")

        protocols = Table(title="Protocol Distribution")
        protocols.add_column("Protocol", style="cyan")
        protocols.add_column("Packets", justify="right")

        for protocol, count in result["protocols"].items():
            protocols.add_row(protocol, str(count))

        console.print(protocols)

        sources = Table(title="Top Source IP Addresses")
        sources.add_column("IP Address")
        sources.add_column("Packets", justify="right")

        for ip, count in result["top_sources"].items():
            sources.add_row(ip, str(count))

        console.print(sources)

        destinations = Table(title="Top Destination IP Addresses")
        destinations.add_column("IP Address")
        destinations.add_column("Packets", justify="right")

        for ip, count in result["top_destinations"].items():
            destinations.add_row(ip, str(count))

        console.print(destinations)

        if output:
            with open(output, "w", encoding="utf-8") as report:
                json.dump(result, report, indent=4)

            console.print(f"[green]JSON report saved: {output}[/green]")

    except Exception as error:
        console.print(f"[bold red]Analysis failed: {error!r}[/bold red]")
        raise typer.Exit(code=1)


if __name__ == "__main__":
    app()
