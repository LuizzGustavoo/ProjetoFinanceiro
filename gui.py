import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime
from storage import carregar_aportes, salvar_aportes
import ttkbootstrap as tb
from ttkbootstrap.constants import *

class AportesApp:
    def __init__(self, root):
        self.root = root
        self.root.title("💰 Controle de Aportes")
        self.aportes = carregar_aportes()

        # Usando widgets do ttkbootstrap diretamente
        self.frame = tb.Frame(root, padding=10)
        self.frame.pack(fill="both", expand=True)

        self.listbox = tk.Listbox(self.frame, font=("Segoe UI", 11), height=10)
        self.listbox.pack(fill="x", pady=5)

        self.total_label = tb.Label(self.frame, text="Total Investido: R$ 0,00",
                                    font=("Segoe UI", 12, "bold"))
        self.total_label.pack(pady=(5, 15))

        self.btn_adicionar = tb.Button(self.frame, text="➕ Adicionar Aporte",
                                       command=self.adicionar_aporte, bootstyle=SUCCESS)
        self.btn_adicionar.pack(fill="x", pady=2)

        self.btn_editar = tb.Button(self.frame, text="✏️ Editar Aporte",
                                    command=self.editar_aporte, bootstyle=WARNING)
        self.btn_editar.pack(fill="x", pady=2)

        self.btn_remover = tb.Button(self.frame, text="🗑️ Remover Aporte",
                                     command=self.remover_aporte, bootstyle=DANGER)
        self.btn_remover.pack(fill="x", pady=2)

        self.carregar_lista()

    def carregar_lista(self):
        self.listbox.delete(0, tk.END)
        total = 0
        for i, aporte in enumerate(self.aportes):
            try:
                data_br = datetime.strptime(aporte['data'], "%Y-%m-%d").strftime("%d/%m/%Y")
            except Exception:
                data_br = aporte['data']
            texto = f"{i + 1}. {data_br} - R$ {aporte['valor']:.2f}"
            self.listbox.insert(tk.END, texto)
            total += aporte['valor']
        total_str = f"{total:.2f}".replace(".", ",")
        self.total_label.config(text=f"Total Investido: R$ {total_str}")

    def adicionar_aporte(self):
        data_input = simpledialog.askstring("Data", "Digite a data (DD/MM/AAAA):")
        if not data_input:
            return
        try:
            data_iso = datetime.strptime(data_input, "%d/%m/%Y").strftime("%Y-%m-%d")
            valor_str = simpledialog.askstring("Valor", "Digite o valor:")
            if not valor_str:
                return
            valor = float(valor_str.replace(",", "."))
            self.aportes.append({'data': data_iso, 'valor': valor})
            salvar_aportes(self.aportes)
            self.carregar_lista()
        except ValueError:
            messagebox.showerror("Erro", "Data ou valor inválido!")

    def editar_aporte(self):
        selecao = self.listbox.curselection()
        if not selecao:
            messagebox.showinfo("Info", "Selecione um aporte para editar.")
            return
        idx = selecao[0]
        atual = self.aportes[idx]

        data_br = datetime.strptime(atual['data'], "%Y-%m-%d").strftime("%d/%m/%Y")
        nova_data = simpledialog.askstring("Editar Data", "Nova data (DD/MM/AAAA):", initialvalue=data_br)
        if not nova_data:
            return
        try:
            nova_iso = datetime.strptime(nova_data, "%d/%m/%Y").strftime("%Y-%m-%d")
            novo_valor_str = simpledialog.askstring("Editar Valor", "Novo valor:", initialvalue=str(atual['valor']))
            if not novo_valor_str:
                return
            novo_valor = float(novo_valor_str.replace(",", "."))
            self.aportes[idx] = {'data': nova_iso, 'valor': novo_valor}
            salvar_aportes(self.aportes)
            self.carregar_lista()
        except ValueError:
            messagebox.showerror("Erro", "Data ou valor inválido!")

    def remover_aporte(self):
        selecao = self.listbox.curselection()
        if not selecao:
            messagebox.showinfo("Info", "Selecione um aporte para remover.")
            return
        idx = selecao[0]
        aporte = self.aportes.pop(idx)
        salvar_aportes(self.aportes)
        self.carregar_lista()
        messagebox.showinfo("Removido", f"Aporte em {aporte['data']} removido com sucesso!")
