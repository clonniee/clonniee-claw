import typer
from rich.console import Console 
from rich.panel import Panel
# from rich.status import Status    future adding loading ui for cmd till bot replies 
import questionary
from pyfiglet import Figlet 
from .modes.Agent.Agentmode import AgentMode


app = typer.Typer()
console = Console()
fig = Figlet(font="starwars")
banner = fig.renderText("ClONNiEE CLAw")

@app.command()
def wakeup() :
    console.print(
        Panel.fit(f"[bold cyan]{banner}[/bold cyan]\n\n\n ", border_style="cyan"),
        justify="center"
    )
    console.print(f"[bold green] hellow boi ! [/bold green]")
    
    while True : 
        answer = questionary.select(
            "Choose your mode : ",
            choices=[
                "CLI",
                "Telegram",
                "Exit"
            ]
        ).ask()

        if answer == "CLI" :
            print("Entered CLI mode  .......")
            answer = questionary.select(
            "what we doing today : ",
            choices=[
                "Agent",
                "plan",
                "search",
                "back"
            ]
            ).ask()

            if answer == "Agent":
                # try : 
                AgentMode()
                # except Exception as e:
                #     print(f"Error occured ! {e}")


            if answer == "plan" :
                continue

            if answer == "search" :
                continue
            
            if answer == "back" :
                return 




        if answer == "Telegram" :
            print("Work in progress......") 

        if answer == "Exit" :
            break       

  




if __name__ == "__main__" :
    app()











# def main():
#     print("Hello from clonniee-claw!")


# if __name__ == "__main__":
#     main()
