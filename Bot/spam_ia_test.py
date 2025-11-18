import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split


dados = {
    'texto': [
        'Ganhe dinheiro rápido agora!', # Spam
        'Reunião confirmada para as 14h', # Ham (Legítimo)
        'Você foi selecionado para um prêmio', # Spam
        'Relatório mensal do projeto em anexo', # Ham
        'Aumente o tamanho do seu...', # Spam
        'Oi, vamos almoçar amanhã?', # Ham
        'Oferta imperdível clique aqui', # Spam
        'Fatura do cartão de crédito vencendo', # Ham (cuidado, parece spam as vezes)
        'Prince da Nigéria quer te dar dinheiro', # Spam
        'Código de verificação do Google' # Ham
    ],
    'classe': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0] # 1 = SPAM, 0 = NÃO SPAM
}

df = pd.read_csv("emails.csv") if False else pd.DataFrame(dados) # Exemplo didático

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['texto']) # Transforma as frases em matrizes numéricas
y = df['classe'] # As respostas certas


modelo.fit(X, y)

print("🤖 IA Treinada e pronta para filtrar!")
print("-" * 30)


def analisar_email(assunto_email):
    vetor_email = vectorizer.transform([assunto_email])
    
    predicao = modelo.predict(vetor_email)
    
    if predicao[0] == 1:
        acao = "🗑️ MOVER PARA LIXEIRA"
        tipo = "SPAM DETECTADO"
    else:
        acao = "📥 MANTER NA CAIXA DE ENTRADA"
        tipo = "EMAIL LEGÍTIMO"
        
    return f"Assunto: '{assunto_email}'\nAnalise: {tipo}\nAção: {acao}\n"


novos_emails = [
    "Promoção relâmpago compre agora", 
    "Segue o código fonte do projeto", 
    "Você ganhou um iphone grátis",    
    "Mãe, me liga quando der"         
]

for email in novos_emails:
    print(analisar_email(email))
