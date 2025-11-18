import pandas as pd
import imaplib
import email
from email.header import decode_header
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# ==========================================
# PARTE 1: TREINAR A IA (O CÉREBRO)
# ==========================================
print("🧠 Treinando a IA...")
dados = {
    'texto': [
        'Ganhe dinheiro rápido agora!', 'Reunião confirmada',
        'Você foi selecionado para um prêmio', 'Relatório em anexo',
        'Aumente o tamanho do seu...', 'Oi, vamos almoçar?',
        'Oferta imperdível', 'Fatura do cartão',
        'Prince da Nigéria dinheiro', 'Código de segurança'
    ],
    'classe': [1, 0, 1, 0, 1, 0, 1, 0, 1, 0] # 1=Spam
}
df = pd.DataFrame(dados)
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['texto'])
modelo = MultinomialNB()
modelo.fit(X, df['classe'])
print("✅ IA Pronta!")


USERNAME = "seu_email@gmail.com"  # <--- COLOQUE SEU EMAIL AQUI
PASSWORD = "xxxx xxxx xxxx xxxx"  # <--- COLOQUE A SENHA DE APP AQUI (NÃO A DO GMAIL)

def conectar_gmail():
    try:
        # Conecta no servidor do Gmail (IMAP)
        mail = imaplib.IMAP4_SSL("imap.gmail.com")
        mail.login(USERNAME, PASSWORD)
        mail.select("inbox") # Seleciona a caixa de entrada
        return mail
    except Exception as e:
        print("❌ Erro de conexão (Verifique senha de app):", e)
        return None


mail = conectar_gmail()

if mail:
    print("\n🔎 Procurando os últimos 3 emails...")
    # Pega os 3 ultimos emails
    status, mensagens = mail.search(None, "ALL")
    ids_emails = mensagens[0].split()[-3:] 

    for num in ids_emails:
        # Baixa o email
        status, dados_msg = mail.fetch(num, "(RFC822)")
        for response in dados_msg:
            if isinstance(response, tuple):
                msg = email.message_from_bytes(response[1])
                
                # Decodifica o Assunto
                assunto, encoding = decode_header(msg["Subject"])[0]
                if isinstance(assunto, bytes):
                    assunto = assunto.decode(encoding if encoding else "utf-8")
                
                # A IA ANALISA O ASSUNTO
                vetor = vectorizer.transform([assunto])
                previsao = modelo.predict(vetor)[0]
                
                resultado = "🔴 É SPAM!" if previsao == 1 else "🟢 É Seguro"
                
                print(f"------------------------------------------------")
                print(f"📧 Assunto: {assunto}")
                print(f"🤖 A IA diz: {resultado}")
                
                
    mail.close()
    mail.logout()