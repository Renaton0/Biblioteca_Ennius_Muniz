import csv
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

import customtkinter as ctk

import repositorio

ctk.set_appearance_mode("light")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Biblioteca Ennius Muniz")
        self.geometry("900x560")

       
        form = ctk.CTkFrame(self)
        form.pack(fill="x", padx=10, pady=10)

        self.campos = {}
        for i, nome in enumerate(["ISBN", "Título", "Gênero", "Editora", "Ano"]):
            ctk.CTkLabel(form, text=nome).grid(row=0, column=i, padx=5, sticky="w")
            entrada = ctk.CTkEntry(form, width=150)
            entrada.grid(row=1, column=i, padx=5, pady=(0, 10))
            self.campos[nome] = entrada

        ctk.CTkButton(form, text="Salvar", command=self.salvar).grid(row=2, column=0, padx=5, pady=5)
        ctk.CTkButton(form, text="Excluir", fg_color="#c0392b", command=self.excluir).grid(row=2, column=1, padx=5, pady=5)
        ctk.CTkButton(form, text="Exportar CSV", fg_color="#27ae60", command=self.exportar_csv).grid(row=2, column=2, padx=5, pady=5)

      
        busca = ctk.CTkFrame(self)
        busca.pack(fill="x", padx=10)
        self.campo_busca = ctk.CTkEntry(busca, placeholder_text="Buscar por título...", width=400)
        self.campo_busca.pack(side="left", padx=5, pady=5)
        ctk.CTkButton(busca, text="Pesquisar", command=self.pesquisar).pack(side="left", padx=5)
        ctk.CTkButton(busca, text="Mostrar todos", command=self.carregar).pack(side="left", padx=5)

   
        colunas = ("codigo", "isbn", "titulo", "genero", "editora", "ano")
        self.grade = ttk.Treeview(self, columns=colunas, show="headings")
        larguras = [60, 120, 260, 130, 140, 60]
        for col, larg in zip(colunas, larguras):
            self.grade.heading(col, text=col.capitalize())
            self.grade.column(col, width=larg)
        self.grade.pack(fill="both", expand=True, padx=10, pady=10)

        self.carregar()

    def preencher(self, livros):
        self.grade.delete(*self.grade.get_children())
        for livro in livros:
            self.grade.insert("", tk.END, values=livro)

    def carregar(self):
        try:
            self.preencher(repositorio.listar_livros())
        except Exception as erro:
            messagebox.showerror("Erro", f"Não foi possível carregar os livros:\n{erro}")

    def pesquisar(self):
        try:
            self.preencher(repositorio.buscar_livros(self.campo_busca.get()))
        except Exception as erro:
            messagebox.showerror("Erro", f"Falha na busca:\n{erro}")

    def salvar(self):
        valores = [self.campos[n].get().strip() for n in ["ISBN", "Título", "Gênero", "Editora", "Ano"]]
        if not all(valores):
            messagebox.showwarning("Atenção", "Preencha todos os campos.")
            return
        if not valores[4].isdigit():
            messagebox.showwarning("Atenção", "O ano deve ser um número.")
            return
        try:
            repositorio.inserir_livro(*valores)
            messagebox.showinfo("Sucesso", "Livro cadastrado!")
            for entrada in self.campos.values():
                entrada.delete(0, tk.END)
            self.carregar()
        except Exception as erro:
            messagebox.showerror("Erro", f"Não foi possível salvar:\n{erro}")

    def excluir(self):
        selecionado = self.grade.selection()
        if not selecionado:
            messagebox.showwarning("Atenção", "Selecione um livro na lista.")
            return
        codigo, _, titulo, *_ = self.grade.item(selecionado[0], "values")
        if messagebox.askyesno("Confirmar", f"Excluir o livro '{titulo}'?"):
            try:
                repositorio.excluir_livro(codigo)
                self.carregar()
            except Exception as erro:
                messagebox.showerror("Erro", f"Não foi possível excluir:\n{erro}")

    def exportar_csv(self):
        caminho = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if not caminho:
            return
        with open(caminho, "w", newline="", encoding="utf-8-sig") as arquivo:
            escritor = csv.writer(arquivo, delimiter=";")
            escritor.writerow(["Código", "ISBN", "Título", "Gênero", "Editora", "Ano"])
            for item in self.grade.get_children():
                escritor.writerow(self.grade.item(item, "values"))
        messagebox.showinfo("Exportado", f"Arquivo salvo em:\n{caminho}")


if __name__ == "__main__":
    App().mainloop()
