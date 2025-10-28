# Sistema Bancário Simples em Python

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 🏦 Descrição

Este projeto é um sistema bancário de linha de comando (CLI) desenvolvido em Python. Ele simula as operações básicas de um banco, permitindo o cadastro de usuários, autenticação, transações financeiras e funcionalidades administrativas.

O principal objetivo do projeto é demonstrar o uso de persistência de dados com a biblioteca `shelve`, além da manipulação de datas e pausas temporizadas para melhorar a experiência do usuário no terminal.

## ✨ Funcionalidades

O sistema é dividido em três áreas principais:

* **1. Registro de Usuário:**
    * Permite que novos usuários criem uma conta.
    * Oferece a opção de alterar a senha, exigindo a senha atual para a troca.

* **2. Área do Usuário (requer autenticação):**
    * **Depósito:** Adiciona valor ao saldo da conta.
    * **Saque:** Retira valor do saldo, se houver fundos suficientes.
    * **Pix (Transferência):** Transfere um valor para a conta de outro usuário cadastrado.
    * Todas as transações (depósito, saque e transferência) são registradas em um arquivo `Logs.txt` com data e hora.

* **3. Área do Administrador (requer login "admin" e senha "admin"):**
    * **Limpeza de Dados:** Apaga todos os usuários e dados do banco de dados.
    * **Consulta de Usuários:** Lista todos os usuários cadastrados no sistema.
    * **Ver Saldo de Usuário:** Permite que o administrador consulte o saldo de um usuário específico.

## 📚 Bibliotecas Utilizadas

Este projeto utiliza três bibliotecas padrão do Python para gerenciar suas funcionalidades:

### 1. `shelve`
A biblioteca `shelve` é o coração do armazenamento de dados deste projeto. Ela permite criar um arquivo de banco de dados (neste caso, `usuarios_db`) que se comporta como um dicionário persistente.

* **Uso no projeto:**
    * Armazena os dados dos usuários, como nome de usuário, senha e saldo.
    * Permite que os dados sejam salvos entre as execuções do programa, garantindo que as informações não sejam perdidas ao fechar o terminal.
    * As funções `criar_usuario`, `consultar_saldo` e `atualizar_saldo` interagem diretamente com o arquivo `shelve` para ler e escrever dados.

### 2. `datetime`
O módulo `datetime` é usado para obter a data e a hora exatas no momento em que uma transação é realizada.

* **Uso no projeto:**
    * Na área do usuário, sempre que um depósito, saque ou transferência é realizado com sucesso, a função `datetime.now()` captura o timestamp atual.
    * Esse timestamp é formatado como `DD/MM/YYYY HH:MM:SS` e salvo no arquivo `Logs.txt` para criar um registro histórico de todas as operações financeiras.

### 3. `time`
O módulo `time` é utilizado para melhorar a experiência do usuário (UX) no terminal, introduzindo pequenas pausas.

* **Uso no projeto:**
    * A função `time.sleep()` é chamada antes da exibição de menus e mensagens importantes.
    * Isso cria um efeito de "carregamento" ou "digitação", tornando a interface do terminal menos abrupta e mais agradável de usar.

## 🚀 Como Executar

Para executar este projeto, você precisa ter o **Python 3** instalado.

1.  Certifique-se de que os arquivos `menuOPCÕES.py`, `usuarios_db` e `Logs.txt` estejam no mesmo diretório.
2.  Abra seu terminal ou prompt de comando.
3.  Navegue até o diretório onde os arquivos estão localizados.
4.  Execute o seguinte comando:

    ```bash
    python menuOPCÕES.py
    ```
5.  O menu principal será exibido, e você poderá começar a interagir com o sistema.


## 👨‍💻 Autor

* **Autor:** Allan Henrique Rosa Silva
* **Instituição:** UNIPAC Barbacena
* **Curso:** Ciências da Computação
