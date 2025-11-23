def sent_messages(messages, sent_messages):
    """Exibe as mensagens de uma lista e transfere para uma nova lista"""
    while messages:
        message = messages.pop()
        print(message)
        sent_messages.append(message)


mensagens = ['Hello world', 'vamos nessa', 'refri de laranja']
mensagem_enviada = []
sent_messages(mensagens[:], mensagem_enviada)

print(mensagens)
print(mensagem_enviada)