from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, Label, Button, ProgressBar
from textual.containers import Container, Horizontal, Vertical
from textual.reactive import reactive
from speed_meter import SpeedMonitor
import asyncio

class CyberpunkHUD(Static):
    """A custom widget for the Cyberpunk HUD style speed display."""
    
    download_speed = reactive(0.0)
    upload_speed = reactive(0.0)
    ping = reactive(0.0)
    
    def render(self) -> str:
        return (
            f"[bold cyan]>> SYSTEM MONITORING...[/]\n"
            f"[bold magenta]DOWNLOAD:[/] [bold white]{self.download_speed:.2f} Mbps[/]\n"
            f"[bold green]UPLOAD:  [/] [bold white]{self.upload_speed:.2f} Mbps[/]\n"
            f"[bold yellow]LATENCY: [/] [bold white]{self.ping:.2f} ms[/]"
        )

class CyberpunkSpeedApp(App):
    """A cyberpunk-themed internet speed meter."""
    
    CSS = """
    Screen {
        background: #000000;
        color: #00FF00;
        font-family: 'Courier New', Courier, monospace;
    }

    #hud {
        border: double #00FF00;
        padding: 1;
        margin: 1;
        height: auto;
        background: #0a0a0a;
    }

    .metric-label {
        color: #00FFFF;
        text-shadow: 2px 2px #FF00FF;
    }

    Button {
        background: #1a1a1a;
        color: #00FF00;
        border: tall #00FF00;
    }

    Button:hover {
        background: #00FF00;
        color: #000000;
    }

    ProgressBar {
        color: #FF00FF;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("t", "test_speed", "Run Speed Test"),
    ]

    def __init__(self):
        super().__init__()
        self.monitor = SpeedMonitor()
        self.is_testing = False

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield Vertical(
            CyberpunkHUD(id="hud"),
            Horizontal(
                Button("RUN SPEED TEST", id="test-btn", variant="primary"),
                id="controls"
            ),
            ProgressBar(total=100, show_bar=True, id="progress"),
            id="main-container"
        )
        yield Footer()

    def on_mount(self) -> None:
        self.set_interval(1.0, self.update_live_metrics)

    def update_live_metrics(self) -> None:
        if not self.is_testing:
            self.monitor.update()
            hud = self.query_one(CyberpunkHUD)
            hud.download_speed = self.monitor.download_speed
            hud.upload_speed = self.monitor.upload_speed

    async def action_test_speed(self) -> None:
        await self.run_speed_test()

    async def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "test-btn":
            await self.run_speed_test()

    async def run_speed_test(self) -> None:
        if self.is_testing:
            return
        
        self.is_testing = True
        btn = self.query_one("#test-btn", Button)
        progress = self.query_one("#progress", ProgressBar)
        hud = self.query_one(CyberpunkHUD)
        
        btn.disabled = True
        btn.label = "TESTING..."
        progress.progress = 0
        
        try:
            # Simulate progress for UX
            for i in range(1, 101, 10):
                progress.progress = i
                await asyncio.sleep(0.1)
            
            results = await self.monitor.run_speed_test()
            hud.download_speed = results["download"]
            hud.upload_speed = results["upload"]
            hud.ping = results["ping"]
            
        except Exception as e:
            self.notify(f"Error: {str(e)}", severity="error")
        finally:
            self.is_testing = False
            btn.disabled = False
            btn.label = "RUN SPEED TEST"
            progress.progress = 100

if __name__ == "__main__":
    app = CyberpunkSpeedApp()
    app.run()
