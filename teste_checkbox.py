import tkinter as tk

window = tk.Tk()
window.title('Janela')
window.geometry('300x260')

label = tk.Label(window, bg='white', width=30, text='Dias da semana')
label.pack(pady=8)

# lista com nomes dos dias
days = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']

# cria IntVars dinamicamente
vars = [tk.IntVar(value=0) for _ in days]

def format_days(selected):
    """Formata a lista selected em uma string legível:
       [] -> 'Nenhum dia'
       ['Segunda'] -> 'Segunda'
       ['Segunda','Terça'] -> 'Segunda e Terça'
       ['Seg1','Seg2','Seg3'] -> 'Seg1, Seg2 e Seg3'"""
    if not selected:
        return 'Nenhum dia'
    if len(selected) == 1:
        return selected[0]
    if len(selected) == 2:
        return f'{selected[0]} e {selected[1]}'
    return ', '.join(selected[:-1]) + ' e ' + selected[-1]

def print_selection():
    # pega os dias selecionados
    selecionados = [day for var, day in zip(vars, days) if var.get() == 1]

    if len(selecionados) == 0:
        texto = 'Nenhum dia'
    elif len(selecionados) == len(days):
        texto = 'Todos os dias'
    else:
        texto = format_days(selecionados)

    label.config(text=texto)

# cria os checkbuttons em um loop
for var, day in zip(vars, days):
    cb = tk.Checkbutton(window, text=day, variable=var, onvalue=1, offvalue=0, command=print_selection)
    cb.pack(anchor='w', padx=10)

window.mainloop()
