import nltk
from nltk.chat.util import Chat, reflections

lista = [
    [
        f"oi|Olá|Eai",
        ["Ola", "Oi", "Eai, tudo bem?"]
    ],

    [
        f"Qual é seu nome?",
        ["Meu nome é Pocco, seu assistente virtual!", 
        "Eu sou o Pocco, prazer em te conhecer!"]   
    ],
    [
        f"Como está o tempo hoje?",
        ["O tempo está bom hoje!", "Está ensolarado e quente!", "Está chovendo, melhor usar guarda-chuva!"]
    ],
    [
        f"Tchau|Até mais|Até logo",
        ["Até mais!", "Tchau!", "Até logo!"]
    ]
    
]

def pocco_chat():
    print("Olá! Eu sou o Pocco, seu assistente virtual. Como posso ajudar você hoje?")
    chat = Chat(lista, reflections)
    chat.converse()

    while True:
        try:
            respost = chat.respond(input())
            print(respost)
        except KeyboardInterrupt:
            break
pocco_chat() 