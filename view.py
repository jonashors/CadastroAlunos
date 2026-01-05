import sqlite3



#criando conexão
try:
    conn = sqlite3.connect('cadastro_aluno.db')
    print("Conexão estabelecida com sucesso")
except sqlite3.Error as e:
    print("Erro ao conectar ao banco de dados:", e)

#Insirindo na Tabela de Cursos
def criar_curso(i):
    with conn:
        cur = conn.cursor()
        query = "INSERT INTO cursos (nome, duracao, preco) VALUES (?, ?, ?)"
        cur.execute(query, i)
        
#criar_curso(["Curso de Python", "12 meses", 100.00])
#criar_curso(["Html e CSS", "24 meses", 120.00])
#criar_curso(["Curso de JavaScript", "24 meses", 150.00])
#criar_curso(["Curso de React", "24 meses", 90.00])
#criar_curso(["Curso de Node", "24 meses", 150.00])

#Selecionar Cursos
def ver_cursos():
    lista=[]

    with conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM cursos")
        linha = cur.fetchall()
        for i in linha:
            lista.append(i)
    return lista



#Atualizar Cursos
def atualizar_curso(i):
    with conn:
        cur = conn.cursor()
        query = "UPDATE Cursos SET nome = ?, duracao = ?, preco = ? WHERE id = ?"
        cur.execute(query, i)
l = ["Curso de Python", "9 meses", 100.00, 1]
#atualizar_curso(l)


def deletar_curso(i):
    with conn:
        cur = conn.cursor()
        query = "DELETE FROM Cursos WHERE id = ?"
        cur.execute(query, i)

#deletar_curso([5])
print(ver_cursos())

#criar Turmas
def criar_turma(i):
    with conn:
        cur = conn.cursor()
        query = "INSERT INTO turmas (nome, curso_nome, data_inicio) VALUES (?, ?, ?)"
        cur.execute(query, i)


def ver_turmas():
    lista=[]

    with conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM turmas")
        linha = cur.fetchall()
        for i in linha:
            lista.append(i)
    return lista


def atualizar_turma(i):
    with conn:
        cur = conn.cursor()
        query = "UPDATE Turmas SET nome=?, curso_nome=?, data_inicio=? WHERE id=? "
        cur.execute(query, i)
l = ["Curso de Python", "9 meses", 100.00, 1]
#atualizar_turma(l)

def deletar_turma(i):
    with conn:
        cur = conn.cursor()
        query = "DELETE FROM turmas WHERE id = ?"
        cur.execute(query, i)

def criar_aluno(i):
    with conn:
        cur = conn.cursor()
        query = "INSERT INTO alunos (nome, email, telefone, sexo, imagem, data_nascimento, cpf, turma_nome) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)"
        cur.execute(query, i)

def ver_alunos():
    lista=[]

    with conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM alunos")
        linha = cur.fetchall()
        for i in linha:
            lista.append(i)
    return lista

def atualizar_aluno(i):
    with conn:
        cur = conn.cursor()
        query = "UPDATE Alunos SET nome=?, email=?, telefone=?, sexo=?, imagem=?, data_nascimento=?, cpf=?, turma_nome=? WHERE id=? "
        cur.execute(query, i)
l = ["Curso de Python", "9 meses", 100.00, 1]
#atualizar_aluno(l)

def deletar_aluno(i):
    with conn:
        cur = conn.cursor()
        query = "DELETE FROM alunos WHERE id = ?"
        cur.execute(query, i)







