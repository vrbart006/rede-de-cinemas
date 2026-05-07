import sys
import os

# Allow running from any directory
sys.path.insert(0, os.path.dirname(__file__))

from cinema.database import init_db
from cinema.view.registro_view import RegistroPublicoView


def main():
    init_db()
    view = RegistroPublicoView()
    view.exibir_menu()


if __name__ == "__main__":
    main()
