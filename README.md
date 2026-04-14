# Atividade Cliente-Servidor UDP e TCP

Este projeto tem um script Python com exemplos de comunicacao cliente-servidor usando UDP e TCP.

O cliente envia uma frase para o servidor, e o servidor responde com:

- quantidade de caracteres;
- quantidade de palavras;
- frase invertida;
- verificacao de palindromo;
- IP do cliente;
- data e hora do servidor.

## Requisitos

- Python instalado.
- Dois terminais abertos na pasta do projeto.

Para entrar na pasta do projeto:

```powershell
cd C:\Users\Pichau\Documents\socket
```

## Como testar UDP

Abra o primeiro terminal e execute:

```powershell
python atividade.py
```

Escolha a opcao:

```text
1 - Servidor UDP
```

Deixe esse terminal aberto. Ele ficara aguardando mensagens.

Agora abra um segundo terminal na mesma pasta e execute:

```powershell
python atividade.py
```

Escolha a opcao:

```text
2 - Cliente UDP
```

Digite uma frase no cliente, por exemplo:

```text
arara
```

O cliente deve receber uma resposta parecida com:

```text
Resposta do servidor:
- Frase recebida: arara
- Quantidade de caracteres: 5
- Quantidade de palavras: 1
- Frase invertida: arara
- E palindromo: sim
- IP do cliente: 127.0.0.1
- Data e hora do servidor: 14/04/2026 19:40:00
```

Para sair do cliente, digite:

```text
sair
```

## Como testar TCP

Abra o primeiro terminal e execute:

```powershell
python atividade.py
```

Escolha a opcao:

```text
3 - Servidor TCP
```

Deixe esse terminal aberto. Ele ficara aguardando conexoes.

Agora abra um segundo terminal na mesma pasta e execute:

```powershell
python atividade.py
```

Escolha a opcao:

```text
4 - Cliente TCP
```

Digite uma frase no cliente, por exemplo:

```text
socorram me subi no onibus em marrocos
```

O cliente deve receber a resposta processada pelo servidor.

Para sair do cliente, digite:

```text
sair
```

## Observacoes

- Sempre inicie o servidor antes do cliente.
- O servidor UDP usa a porta `12000`.
- O servidor TCP usa a porta `13000`.
- O endereco usado para testes locais e `127.0.0.1`.
- Para encerrar o servidor, pressione `Ctrl+C` no terminal em que ele esta rodando.
