from tkinter.ttk import *
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog as fd
from  PIL import Image, ImageTk

#cores
co0 = "#2e2d2b" #preto
co1 = "#feffff" #branco
co2 = "#e5e5e5" #cinza
co3 = "#00ao95" #azul
co4 = "#403d3d" #vermelho
co5 = "#003452" #azul escuro
co6 = "#ef5350" #vermelho escuro
co7 = "#038cfc" #azul claro
co8 = "#263238" #cinza escuro
co9 = "#e9edf5" #cinza escuro

#criando janela
janela = Tk()
janela.title("Cadastro de Alunos")
janela.geometry("850x620")
janela.configure(background=co1)
janela.resizable(width=False, height=False)
style = ttk.Style(janela)
style.theme_use("clam")

#criando frames
frame_logo = Frame(janela, width=850, height=52, bg=co7)
frame_logo.grid(row=0, column=0, pady=0, padx=0, sticky="nsew")

ttk.Separator(janela, orient=HORIZONTAL).grid(row=1, columnspan=1, ipadx=680)

frame_dados = Frame(janela, width=850, height=65, bg=co1)
frame_dados.grid(row=2, column=0, pady=0, padx=0, sticky="nsew")

ttk.Separator(janela, orient=HORIZONTAL).grid(row=3, columnspan=1, ipadx=680)

frame_detalhes = Frame(janela, width=850, height=200, bg=co1)
frame_detalhes.grid(row=4, column=0, pady=0, padx=10, sticky="nsew")

frame_tabela = Frame(janela, width=850, height=200, bg=co1)
frame_tabela.grid(row=5, column=0, pady=0, padx=10, sticky="nsew")

#Preenchedo Frame Logo

app_lg = Image.open("Logo.png")
app_lg = app_lg.resize((50,50))
app_lg = ImageTk.PhotoImage(app_lg)
app_logo = Label(frame_logo, image=app_lg, text="cadastro_aluno", width=850, compound=LEFT, relief = RAISED, anchor=NW, font=("Ivy", 15, "bold"), bg=co7, fg=co1)
app_logo.place(x=0, y=0)

#função cadastro Alunos

def cadastro_aluno():
    print("Cadastro de Alunos")

#função para adicionar cursos e turmas

def adiconar():
    print("Cursos e Turmas")

#função para salvar
def salvar():
    print("Salvar")
    
def controle(i):
    #cadastar de alunos
    if i == "Cadastro":
        for widget in frame_detalhes.winfo_children():
            widget.destroy()
        
        for widget in frame_tabela.winfo_children():
            widget.destroy()

        cadastro_aluno()
    
    if i == "Adicionar":
        for widget in frame_detalhes.winfo_children():
            widget.destroy()
        
        for widget in frame_tabela.winfo_children():
            widget.destroy()
       
        adiconar()
    
    if i == "Salvar":
        for widget in frame_detalhes.winfo_children():
            widget.destroy()
        
        for widget in frame_tabela.winfo_children():
            widget.destroy()
       
        salvar()
        
        



#botões
app_img_cadastro = Image.open("plus.png")
app_img_cadastro = app_img_cadastro.resize((18,18))
app_img_cadastro = ImageTk.PhotoImage(app_img_cadastro)
app_cadastro = Button(frame_dados, command=lambda:controle("Cadastro"), image=app_img_cadastro, text="Cadastro", width=100, compound=LEFT, overrelief=RIDGE, font=("Ivy", 11), bg=co1, fg=co0)
app_cadastro.place(x=10, y=30)

app_img_adicionar= Image.open("plus.png")
app_img_adicionar = app_img_adicionar.resize((18,18))
app_img_adicionar = ImageTk.PhotoImage(app_img_adicionar)
app_adicionar = Button(frame_dados, command=lambda:controle("Adicionar"), image=app_img_adicionar, text="Adicionar", width=100, compound=LEFT, overrelief=RIDGE, font=("Ivy", 11), bg=co1, fg=co0)
app_adicionar.place(x=123, y=30)

app_img_salvar= Image.open("salvar.png")
app_img_salvar = app_img_salvar.resize((18,18))
app_img_salvar = ImageTk.PhotoImage(app_img_salvar)
app_salvar = Button(frame_dados, command=lambda:controle("Salvar"), image=app_img_salvar, text="Salvar", width=100, compound=LEFT, overrelief=RIDGE, font=("Ivy", 11), bg=co1, fg=co0)
app_salvar.place(x=236, y=30)










janela.mainloop()