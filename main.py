import tkinter as tk
import random

global cuvant_secret, litere, n, incercari, lit
afisare = None

incercari = 10
# am nevoie de un canvas ca sa pot derula jocul

def verifica():
        
        global cuvant_secret, litere, n, incercari, container

        if(len(lit.get()) == 1 or len(lit.get()) == n):
                pass
        else:
                tk.Label(container, text = "Incearca din nou! Ceva nu a functionat corect!", font = ("Arial", 15)).grid()
                return
    

        if incercari == 1:
            return tk.Label(container, text = f"Ai pierdut! Cuvantul era: {cuvant_secret}", fg = "red", font = ("Arial", 15)).grid()
        else:
            if lit.get() in cuvant_secret:
                if len(lit.get()) == 1:
                    for i in range(n):
                        if cuvant_secret[i] == lit.get():
                            litere[i] = lit.get()
                    if '_' not in litere:
                        tk.Label(container, text = "Ai ghicit!", fg = "#006600", font = ("Arial", 15)).grid()
                        return 
                else:
                    tk.Label(container, text = "Ai ghicit!", fg = "#006600", font = ("Arial", 15)).grid()
                    return
            else:
                incercari -= 1
                tk.Label(container, text = f"Ai {incercari} incercari. Introdu o MAJUSCULA sau cuvantul: ", font = ("Arial", 15)).grid(row = 1, column = 0)
        
        global afisare
        afisare.config(text = " ".join(litere))

def porneste_joc(): #cod joc

    global cuvant_secret, litere, n, incercari, container, afisare
#

    numele = e.get()
    if numele != "":
        tk.Label(joc_frame, text = f"Salut, {numele}! Sa incepem jocul.", font = ("Arial", 15)).pack(pady = 10)
    else:
        return tk.Label(joc_frame, text = "Nu ai introdus un nume! Mai incearca.", font = ("Arial", 15), fg = "#9c170e").pack()

    f = open("words.txt")
    cuvinte = [linie.strip() for linie in f.readlines()]
    f.close()

    incercari = 10
    global cuvant_secret

    cuvant_secret = cuvinte[random.randrange(0, len(cuvinte))]
    cuvant_secret = cuvant_secret.upper()


    n = len(cuvant_secret)
    prima_litera = cuvant_secret[0]
    ultima_litera = cuvant_secret[n-1]

    litere = list(cuvant_secret)
    for i in range(n):
        if cuvant_secret[i] == prima_litera or cuvant_secret[i] == ultima_litera:
            pass
        else:
            litere[i] = '_'


    afisare = tk.Label(joc_frame, text = " ".join(litere), font = ("Arial", 15))
    afisare.pack(pady = 15)
    
    container = tk.Frame(joc_frame)
    container.pack()
    tk.Label(container, text = f"Ai {incercari} incercari. Introdu o MAJUSCULA sau cuvantul: ", font = ("Arial", 15)).grid(row = 1, column = 0)

    global lit
    lit = tk.Entry(container, font = ("Arial", 15), fg = "#9c170e")
    lit.grid(row = 1, column = 1)

    buton2 = tk.Button(container, text = "OK", bg = "#00cc00", command = verifica, width = 10)
    buton2.grid(row = 1, column = 2)



root = tk.Tk() #creez fereastra
root.configure(bg = "#f5d5d3")
root.option_add("*Label.Background", "#f5d5d3")
root.title("Spanzuratoarea")
root.geometry("1000x700")

# === Creez canvas-ul ===
C = tk.Canvas(root, bg = "#f5d5d3")
scrollbar = tk.Scrollbar(root, orient = "vertical", command = C.yview)
#creez un frame in Canvas
joc_frame = tk.Frame(C, bg = "#f5d5d3")

def actualizeaza(event):
     C.configure(scrollregion = C.bbox("all")) #bbox("all") da comanda ca tot ce am pus pe canvas sa fie acoperit si sa se afiseze in scroll

joc_frame.bind("<Configure>", actualizeaza)
#bind activeaza o functie asupra unor evenimente mai complexe

C.create_window((0, 0), window = joc_frame, anchor = "nw") #leg frame-ul de canvas, nw = nord - west
C.configure(yscrollcommand = scrollbar.set) #leg canvas de scrollbar
C.pack(side = "left", fill = "both", expand = True) #afisez canvas
scrollbar.pack(side = "right", fill = "y") #afisez scrollbar

#==================================

titlu = tk.Label(joc_frame, text = "Hai sa ne jucam - SPANZURATOAREA", font = ("Arial", 15))
titlu.pack(pady = 10, anchor = "center", fill = "x")

#creez un Frame pentru a folosi grid()

container = tk.Frame(joc_frame)
container.pack(pady = 5)

tk.Label(container, text = "Numele jucatorului: ", font = ("Arial", 15)).grid(row = 1, column = 0)
e = tk.Entry(container, font=("Arial", 15))
e.grid(row = 1, column = 1)

buton = tk.Button(joc_frame, text = "Start joc!", width = 30, command = porneste_joc, bg = "#ff9999", font = ("Arial", 15) )
buton.pack(pady = 10)


root.mainloop() #aplicatia ruleaza continuu
