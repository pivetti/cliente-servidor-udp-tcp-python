from socket import *
from datetime import datetime
import unicodedata


HOST = "127.0.0.1"
UDP_PORT = 12000
TCP_PORT = 13000
BUFFER_SIZE = 2048


def hora_atual():
    return datetime.now().strftime("%d/%m/%Y %H:%M:%S")


def normalizar(texto):
    texto = texto.lower().strip()
    texto = "".join(
        letra
        for letra in unicodedata.normalize("NFD", texto)
        if unicodedata.category(letra) != "Mn"
    )
    return "".join(letra for letra in texto if letra.isalnum())


def montar_resposta(frase, ip_cliente):
    texto_palindromo = normalizar(frase)
    eh_palindromo = texto_palindromo != "" and texto_palindromo == texto_palindromo[::-1]

    return (
        "Resposta do servidor:\n"
        f"- Frase recebida: {frase}\n"
        f"- Quantidade de caracteres: {len(frase)}\n"
        f"- Quantidade de palavras: {len(frase.split())}\n"
        f"- Frase invertida: {frase[::-1]}\n"
        f"- E palindromo: {'sim' if eh_palindromo else 'nao'}\n"
        f"- IP do cliente: {ip_cliente}\n"
        f"- Data e hora do servidor: {hora_atual()}"
    )


def servidor_udp():
    servidor = socket(AF_INET, SOCK_DGRAM)
    servidor.bind(("", UDP_PORT))

    print(f"Servidor UDP aguardando mensagens na porta {UDP_PORT}.")
    print("Pressione Ctrl+C para encerrar.\n")

    while True:
        mensagem, endereco_cliente = servidor.recvfrom(BUFFER_SIZE)
        frase = mensagem.decode()
        ip_cliente = endereco_cliente[0]

        print(f"[UDP] Cliente {endereco_cliente} enviou: {frase}")

        resposta = montar_resposta(frase, ip_cliente)
        servidor.sendto(resposta.encode(), endereco_cliente)


def cliente_udp():
    cliente = socket(AF_INET, SOCK_DGRAM)

    print(f"Cliente UDP enviando para {HOST}:{UDP_PORT}.")
    print("Digite 'sair' para encerrar.\n")

    while True:
        frase = input("Digite uma frase: ")
        if frase.lower().strip() == "sair":
            break

        cliente.sendto(frase.encode(), (HOST, UDP_PORT))
        resposta, _ = cliente.recvfrom(BUFFER_SIZE)
        print("\n" + resposta.decode() + "\n")

    cliente.close()


def servidor_tcp():
    servidor = socket(AF_INET, SOCK_STREAM)
    servidor.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)
    servidor.bind(("", TCP_PORT))
    servidor.listen(1)

    print(f"Servidor TCP aguardando conexoes na porta {TCP_PORT}.")
    print("Pressione Ctrl+C para encerrar.\n")

    while True:
        conexao, endereco_cliente = servidor.accept()
        ip_cliente = endereco_cliente[0]
        print(f"[TCP] Cliente conectado: {endereco_cliente}")

        with conexao:
            while True:
                mensagem = conexao.recv(BUFFER_SIZE)
                if not mensagem:
                    break

                frase = mensagem.decode()
                print(f"[TCP] Cliente {endereco_cliente} enviou: {frase}")

                resposta = montar_resposta(frase, ip_cliente)
                conexao.sendall(resposta.encode())

        print(f"[TCP] Cliente desconectado: {endereco_cliente}")


def cliente_tcp():
    cliente = socket(AF_INET, SOCK_STREAM)
    cliente.connect((HOST, TCP_PORT))

    print(f"Cliente TCP conectado em {HOST}:{TCP_PORT}.")
    print("Digite 'sair' para encerrar.\n")

    with cliente:
        while True:
            frase = input("Digite uma frase: ")
            if frase.lower().strip() == "sair":
                break

            cliente.sendall(frase.encode())
            resposta = cliente.recv(BUFFER_SIZE)
            print("\n" + resposta.decode() + "\n")


def menu():
    print("=" * 45)
    print("  Aplicacao cliente-servidor UDP e TCP")
    print("=" * 45)
    print("1 - Servidor UDP")
    print("2 - Cliente UDP")
    print("3 - Servidor TCP")
    print("4 - Cliente TCP")
    print("=" * 45)

    opcao = input("Escolha uma opcao: ").strip()

    if opcao == "1":
        servidor_udp()
    elif opcao == "2":
        cliente_udp()
    elif opcao == "3":
        servidor_tcp()
    elif opcao == "4":
        cliente_tcp()
    else:
        print("Opcao invalida.")


if __name__ == "__main__":
    menu()
