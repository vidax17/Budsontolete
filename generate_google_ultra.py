import asyncio
import random
import string
import os
from playwright.async_api import async_playwright

# Configurações
FIRST_NAMES = ["Joao", "Maria", "Carlos", "Ana", "Pedro", "Julia"]
LAST_NAMES = ["Silva", "Santos", "Oliveira", "Souza", "Rodrigues"]

def generate_random_email():
    first = random.choice(FIRST_NAMES).lower()
    last = random.choice(LAST_NAMES).lower()
    num = random.randint(100, 999)
    return f"{first}.{last}{num}@gmail.com"

def generate_random_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choices(chars, k=14))

async def create_gmail_account():
    print("🚀 Iniciando criação de conta Gmail...")
    
    async with async_playwright() as p:
        # Inicia o navegador em modo headless (sem tela)
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            # Acessa a página de signup
            await page.goto("https://accounts.google.com/signup", wait_until="networkidle")
            
            # Preenche o nome
            await page.fill('input[aria-label="First name"]', random.choice(FIRST_NAMES))
            await page.fill('input[aria-label="Last name"]', random.choice(LAST_NAMES))
            
            # Gera e preenche o username
            email = generate_random_email()
            username = email.replace("@gmail.com", "")
            await page.fill('input[aria-label="Username"]', username)
            
            # Clica em "Next"
            await page.click('div[role="button"]:has-text("Next")')
            await asyncio.sleep(2)
            
            # Preenche a senha
            password = generate_random_password()
            await page.fill('input[name="Passwd"]', password)
            await page.fill('input[name="PasswdAgain"]', password)
            
            # Clica em "Next"
            await page.click('div[role="button"]:has-text("Next")')
            await asyncio.sleep(3)
            
            # Aceita os termos
            await page.check('input[type="checkbox"]')
            await page.click('div[role="button"]:has-text("I agree")')
            
            # Aguarda a criação da conta (pode levar alguns segundos)
            await asyncio.sleep(10)
            
            # Verifica se a conta foi criada com sucesso
            if "signup" not in page.url:
                print(f"✅ Conta criada com sucesso!")
                print(f"📧 Email: {email}")
                print(f"🔑 Senha: {password}")
                
                # Salva os dados em um arquivo
                with open("account_data.txt", "w") as f:
                    f.write(f"Email: {email}\nSenha: {password}\n")
                
                return email, password
            else:
                print("❌ Falha na criação da conta.")
                return None, None
                
        except Exception as e:
            print(f"Erro: {e}")
            return None, None
        finally:
            await browser.close()

async def main():
    email, password = await create_gmail_account()
    if email and password:
        print("\n💾 Dados salvos em 'account_data.txt'")
    else:
        print("\n⚠️ Não foi possível criar a conta.")

if __name__ == "__main__":
    asyncio.run(main())
