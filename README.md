# Robô de Cotação do Dólar com Selenium

Este projeto é um simples robô (web scraper) desenvolvido em Python que automatiza a busca pela cotação atual do Dólar Americano (USD) em relação ao Real Brasileiro (BRL), utilizando a página de resultados do Google.

## 🎯 Funcionalidades

- Abre uma instância do navegador Google Chrome de forma a não ser detectado como automação.
- Realiza uma busca pela "cotação do dólar hoje".
- Localiza e extrai o valor da cotação exibido no conversor de moedas do Google.
- Exibe o valor formatado e o valor preciso no console.

## 🛠️ Tecnologias Utilizadas

- **Python**: Linguagem de programação principal.
- **Selenium**: Para automação da interação com o navegador.
- **Undetected Chromedriver**: Para evitar a detecção de automação por sites.
- **WebDriver Manager**: Para gerenciar o driver do navegador de forma automática (usado implicitamente pelo `undetected-chromedriver`).

## 🚀 Como Usar

1.  **Clone este repositório:**
    ```bash
    git clone [https://github.com/seu-usuario/seu-repositorio.git](https://github.com/seu-usuario/seu-repositorio.git)
    cd seu-repositorio
    ```

2.  **Instale as dependências:**
    (É uma boa prática criar um arquivo `requirements.txt` com `pip freeze > requirements.txt`)
    ```bash
    pip install -r requirements.txt
    ```

3.  **Execute o script:**
    ```bash
    python dolar_today_robot.py
    ```

## 📝 Exemplo de Saída

O script irá imprimir no console algo como:
```bash
Cotação do dólar hoje: 5,40
```
