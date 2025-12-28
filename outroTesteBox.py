import tkinter as tk
from tkinter import messagebox
import json
import os

FILENAME = 'schedules.json'

# --- Helpers para persistência ---
def load_schedules():
    if not os.path.exists(FILENAME):
        return {}
    try:
        with open(FILENAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return {}

def save_schedules_to_file(schedules):
    try:
        with open(FILENAME, 'w', encoding='utf-8') as f:
            json.dump(schedules, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print("Erro salvando arquivo:", e)
        return False

# --- UI ---
window = tk.Tk()
window.title('Organizador de Estudos')
window.geometry('420x420')
window.resizable(False, False)

# Label e entry para a matéria
frame_top = tk.Frame(window)
frame_top.pack(pady=8, fill='x', padx=10)

tk.Label(frame_top, text='Matéria:').pack(side='left')
subject_entry = tk.Entry(frame_top)
subject_entry.pack(side='left', fill='x', expand=True, padx=(6,0))

# Label de status
status_label = tk.Label(window, text='', fg='green')
status_label.pack(pady=(0,6))

# lista de dias
days = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sábado', 'Domingo']
vars = [tk.IntVar(value=0) for _ in days]

frame_days = tk.LabelFrame(window, text='Dias de estudo')
frame_days.pack(padx=10, pady=6, fill='x')

for var, day in zip(vars, days):
    cb = tk.Checkbutton(frame_days, text=day, variable=var, onvalue=1, offvalue=0)
    cb.pack(anchor='w', padx=6)

# Função que formata os dias selecionados (mesma ideia anterior)
def format_days(selected):
    if not selected:
        return 'Nenhum dia'
    if len(selected) == 1:
        return selected[0]
    if len(selected) == 2:
        return f'{selected[0]} e {selected[1]}'
    return ', '.join(selected[:-1]) + ' e ' + selected[-1]

# Area lateral com lista de horários salvos e botões
frame_right = tk.Frame(window)
frame_right.pack(fill='both', expand=True, padx=10, pady=6)

left_panel = tk.Frame(frame_right)
left_panel.pack(side='left', fill='both', expand=True)

tk.Label(left_panel, text='Matérias salvas:').pack(anchor='w')
listbox = tk.Listbox(left_panel, height=10)
listbox.pack(fill='both', expand=True, pady=6)

btn_frame = tk.Frame(left_panel)
btn_frame.pack(fill='x')
load_btn = tk.Button(btn_frame, text='Carregar', command=lambda: on_listbox_load())
load_btn.pack(side='left', padx=2, pady=2)
delete_btn = tk.Button(btn_frame, text='Excluir', command=lambda: delete_selected())
delete_btn.pack(side='left', padx=2, pady=2)

# botoes de ação (salvar)
bottom_frame = tk.Frame(window)
bottom_frame.pack(fill='x', padx=10, pady=(0,10))

def get_selected_days():
    return [day for var, day in zip(vars, days) if var.get() == 1]

def print_selection_to_label():
    selecionados = get_selected_days()
    texto = 'Nenhum dia' if not selecionados else ('Todos os dias' if len(selecionados) == len(days) else format_days(selecionados))
    status_label.config(text=texto)

# Atualiza a label sempre que um checkbox muda
for var in vars:
    var.trace_add('write', lambda *a: print_selection_to_label())

# ações de salvar/carregar/excluir
def save_schedule():
    subject = subject_entry.get().strip()
    if not subject:
        messagebox.showwarning("Atenção", "Informe o nome da matéria antes de salvar.")
        return

    selected = get_selected_days()
    schedules = load_schedules()
    schedules[subject] = selected
    ok = save_schedules_to_file(schedules)
    if ok:
        status_label.config(text=f"'{subject}' salva. ({len(selected)} dia(s))", fg='green')
        refresh_listbox()
    else:
        status_label.config(text="Erro ao salvar.", fg='red')

def refresh_listbox():
    listbox.delete(0, tk.END)
    schedules = load_schedules()
    for subj in sorted(schedules.keys(), key=str.lower):
        days_str = format_days(schedules[subj]) if schedules[subj] else 'Nenhum dia'
        listbox.insert(tk.END, f"{subj} — {days_str}")

def on_listbox_load():
    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Info", "Selecione uma matéria na lista para carregar.")
        return
    # extrai o nome da matéria (antes do " — ")
    item_text = listbox.get(sel[0])
    subj = item_text.split(' — ')[0]
    schedules = load_schedules()
    days_sel = schedules.get(subj, [])
    # atualiza entry e checkboxes
    subject_entry.delete(0, tk.END)
    subject_entry.insert(0, subj)
    for var, day in zip(vars, days):
        var.set(1 if day in days_sel else 0)
    status_label.config(text=f"Carregado '{subj}'", fg='blue')

def delete_selected():
    sel = listbox.curselection()
    if not sel:
        messagebox.showinfo("Info", "Selecione uma matéria para excluir.")
        return
    item_text = listbox.get(sel[0])
    subj = item_text.split(' — ')[0]
    if not messagebox.askyesno("Confirmar", f"Excluir '{subj}'?"):
        return
    schedules = load_schedules()
    if subj in schedules:
        schedules.pop(subj)
        save_schedules_to_file(schedules)
        refresh_listbox()
        status_label.config(text=f"'{subj}' excluída.", fg='orange')
    else:
        status_label.config(text="Erro: matéria não encontrada.", fg='red')

save_btn = tk.Button(bottom_frame, text='Salvar Matéria', command=save_schedule)
save_btn.pack(side='left', padx=6)
clear_btn = tk.Button(bottom_frame, text='Limpar seleção', command=lambda: clear_selection())
clear_btn.pack(side='left', padx=6)

def clear_selection():
    subject_entry.delete(0, tk.END)
    for var in vars:
        var.set(0)
    status_label.config(text='Limpo.', fg='black')

# Inicializa a listbox com conteúdos do arquivo (se houver)
refresh_listbox()
print_selection_to_label()

window.mainloop()
