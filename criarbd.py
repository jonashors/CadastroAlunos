import sqlite3

#criando conexão
try:
    conn = sqlite3.connect('cadastro_aluno.db')
    print("Conexão estabelecida com sucesso")
except sqlite3.Error as e:
    print("Erro ao conectar ao banco de dados:", e)

#criando tabela de cursos
try:
    with conn:
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS cursos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                duracao TEXT NOT NULL,
                preco REAL
            )
        ''')
        
        print('Tabela de cursos criada com sucesso')
        
except sqlite3.Error as e:
        print("Erro ao criar tabela de cursos:", e)


#criando tabela de turmas
try:
    with conn:
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS turmas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                curso_nome TEXT NOT NULL,
                data_inicio DATE NOT NULL,
                FOREIGN KEY (curso_nome) REFERENCES cursos (nome) ON DELETE CASCADE ON UPDATE CASCADE
            )
        ''')
        
        print('Tabela de turmas criada com sucesso')
        
except sqlite3.Error as e:
        print("Erro ao criar tabela de turmas:", e)


#criando tabela de alunos
try:
    with conn:
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL,
                sexo TEXT NOT NULL,
                imagem TEXT NOT NULL,
                data_nascimento DATE NOT NULL,
                cpf TEXT NOT NULL,
                turma_nome TEXT NOT NULL,
                FOREIGN KEY (turma_nome) REFERENCES turmas (nome) ON DELETE CASCADE     
            )
        ''')
        
        print('Tabela de alunos criada com sucesso')
        
except sqlite3.Error as e:
        print("Erro ao criar tabela de alunos:", e)
