import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from bhodi_doc_analyzer.assistant import ChatApp

def main_menu():
    app = ChatApp()
    app.run()

if __name__ == "__main__":
    main_menu()
