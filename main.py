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

janela = Tk()
janela.title("Cadastro de Alunos")
janela.geometry("850x620")
janela.configure(background=co1)
janela.resizable(width=False, height=False)
style = ttk.Style(janela)
style.theme_use("clam")


frame_dados= Frame(janela, width=850, height=65, bg=co1)
frame_dados.grid(row=2, column=0, pady=0, padx=0, sticky="nsew")

ttk.Separator(janela, orient=HORIZONTAL).grid(row=3, columnspan=1, ipadx=680)

frame_detalhes = Frame(janela, width=850, height=200, bg=co1)
frame_detalhes.grid(row=4, column=0, pady=0, padx=10, sticky="nsew")

frame_tabela = Frame(janela, width=850, height=200, bg=co1)
frame_tabela.grid(row=5, column=0, pady=0, padx=10, sticky="nsew")

#criando frames
frame_logo = Frame(janela, width=850, height=52, bg=c07)
frame_logo.grid(row=0, column=0, pady=0, padx=0, sticky="nsew")
ttk.Separator(janela, orient=HORIZONTAL).grid(row=1, columnspan=1, ipadx=680)

app_lg = Image.open('Logo.png')
app_lg = app_logo.resize((50, 50))
app_lg = ImageTk.PhotoImage(app_logo)
app_logo = Label(frame_logo, imagem=app_lg, text="Cadastro de Alunos", width=850, compound=LEFT, relief=RAISED)
app_logo.place(x=0, y = 0)
















janela.mainloop()

