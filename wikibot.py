import wikipedia
import click
from my_lib.bot import scrape

wikipedia.set_user_agent("MiBotPython/1.0 (jdarizasa@unal.edu.co)")

@click.command()
@click.option('--name', 
                help = 'Web page to scrape')
@click.option('--length', 
                help = 'Sentences to scrape')
def cli(name, length):
    result = scrape(name, length= length)
    click.echo(click.style(f"{result}", fg="blue"))

if __name__ == '__main__':
    cli()