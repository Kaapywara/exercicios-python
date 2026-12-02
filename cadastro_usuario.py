import time
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress
from rich.table import Table

console = Console()

# LOADING

def loading():
    console.print(
        Panel.fit(
            "[cyan]Iniciando sistema de cadastro...[/cyan]",
            border_style="cyan"
        )
    )

    with Progress() as progress:
        task = progress.add_task("[cyan]Carregando sistema[/cyan]", total=100)

        for _ in range(100):
            time.sleep(0.02)
            progress.update(task, advance=1)

    console.print(
        Panel.fit(
            "[green]✔ Sistema carregado com sucesso[/green]",
            border_style="green"
        )
    )

# VALIDAÇÃO DE NOME

def validar_nome():
    while True:
        nome = input("\n👤 Nome completo: ").strip()

        if len(nome) < 3:
            console.print("[red]❌ Nome precisa ter pelo menos 3 caracteres[/red]")
        else:
            return nome


# CONFIRMAÇÃO (EMAIL / SENHA)

def confirmar(campo):
    valor = input(f"\n📌 {campo}: ")
    confirmacao = input(f"📌 Confirmar {campo}: ")

    while valor != confirmacao:
        console.print(f"[red]❌ {campo} não confere[/red]")
        valor = input(f"📌 {campo}: ")
        confirmacao = input(f"📌 Confirmar {campo}: ")

    return valor


# CADASTRO

def cadastro():
    console.print(
        Panel.fit(
            "[bold cyan]FORMULÁRIO DE CADASTRO[/bold cyan]\nPreencha os dados abaixo",
            border_style="cyan"
        )
    )

    nome = validar_nome()
    email = confirmar("email")
    senha = confirmar("senha")

    console.print("\n")

    tabela = Table(title="Resumo do Cadastro")
    tabela.add_column("Campo", style="cyan")
    tabela.add_column("Valor", style="white")

    tabela.add_row("Nome", nome)
    tabela.add_row("Email", email)

    console.print(tabela)

    console.print(
        Panel.fit(
            f"[green]✔ Cadastro concluído! Bem-vindo, {nome}[/green]",
            border_style="green"
        )
    )


# MAIN

def main():
    loading()
    cadastro()


if __name__ == "__main__":
    main()