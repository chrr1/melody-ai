from services.spotify_service import get_spotify_client
from rich import print

def login():
    try:
        sp = get_spotify_client()

        user = sp.current_user()

        print("[green] Login berhasil[/green]")
        print(f"Nama : {user['display_name']}")
        print(f"Email: {user['email']}")

    except Exception as e:
        print(f"[red]Error:[/red] {e}")