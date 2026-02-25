import tkinter as tk
from tkinter import ttk
from tkinter import filedialog
import configparser
import os
from src.api import run


class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Coletor de Relógios Controlid - AFD Downloader")
        self.root.geometry("750x450")

        # ===== FRAME TABELA =====
        frame_tabela = ttk.Frame(root)
        frame_tabela.pack(fill="both", expand=True, padx=10, pady=10)

        colunas = ("numero", "ip", "usuario", "senha")

        self.tree = ttk.Treeview(
            frame_tabela,
            columns=colunas,
            show="headings"
        )

        self.tree.heading("numero", text="Número do Relógio")
        self.tree.heading("ip", text="IP do Relógio")
        self.tree.heading("usuario", text="Usuário")
        self.tree.heading("senha", text="Senha")

        self.tree.column("numero", width=150)
        self.tree.column("ip", width=150)
        self.tree.column("usuario", width=150)
        self.tree.column("senha", width=150)

        scrollbar = ttk.Scrollbar(
            frame_tabela,
            orient="vertical",
            command=self.tree.yview
        )
        self.tree.configure(yscroll=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ===== FRAME PASTA DESTINO =====
        frame_pasta = ttk.Frame(root)
        frame_pasta.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_pasta, text="Pasta destino:").pack(side="left")

        self.entry_pasta = ttk.Entry(frame_pasta)
        self.entry_pasta.pack(side="left", fill="x", expand=True, padx=5)

        btn_buscar = ttk.Button(
            frame_pasta,
            text="Selecionar",
            command=self.selecionar_pasta
        )
        btn_buscar.pack(side="left")

        # ===== BOTÃO DE AÇÃO =====
        frame_botao = ttk.Frame(root)
        frame_botao.pack(fill="x", padx=10, pady=10)

        btn_executar = ttk.Button(
            frame_botao,
            text="Executar",
            command=self.executar
        )
        btn_executar.pack(pady=5)

        # ===== FRAME STATUS =====
        frame_status = ttk.Frame(root)
        frame_status.pack(fill="x", padx=10, pady=5)

        ttk.Label(frame_status, text="Status:").pack(side="left")

        self.status_label = ttk.Label(
            frame_status,
            text="Aguardando...",
            foreground="gray"
        )
        self.status_label.pack(side="left", padx=5)

        # ===== FRAME PROGRESSO =====
        frame_progresso = ttk.Frame(root)
        frame_progresso.pack(fill="x", padx=10, pady=5)

        self.progress_bar = ttk.Progressbar(
            frame_progresso,
            mode="determinate",
            length=300,
            maximum=100
        )
        self.progress_bar.pack(side="left", fill="x", expand=True, padx=5)

        self.progress_label = ttk.Label(
            frame_progresso,
            text="0%",
            width=5
        )
        self.progress_label.pack(side="left", padx=5)

        # Carregar dados do INI
        self.carregar_relogios()

    def carregar_relogios(self):
        caminho_ini = os.path.join(os.getcwd(), "relogios.ini")

        if not os.path.exists(caminho_ini):
            self.status_label.config(
                text="Erro: Arquivo relogios.ini não encontrado",
                foreground="red"
            )
            print("Arquivo relogios.ini não encontrado.")
            return

        config = configparser.ConfigParser()
        config.read(caminho_ini)

        relogios_carregados = 0
        for secao in config.sections():
            numero = config[secao].get("numero", "")
            ip = config[secao].get("ip", "")
            usuario = config[secao].get("usuario", "")
            senha = config[secao].get("senha", "")

            self.tree.insert("", tk.END, values=(numero, ip, usuario, senha))
            relogios_carregados += 1

        if relogios_carregados == 0:
            self.status_label.config(
                text="Erro: Nenhum relógio encontrado no arquivo relogios.ini",
                foreground="red"
            )
        else:
            self.status_label.config(
                text=f"{relogios_carregados} relógio(s) carregado(s) com sucesso",
                foreground="green"
            )

    def selecionar_pasta(self):
        pasta = filedialog.askdirectory()
        if pasta:
            self.entry_pasta.delete(0, tk.END)
            self.entry_pasta.insert(0, pasta)

    def executar(self):
        pasta = self.entry_pasta.get()

        if not pasta:
            self.status_label.config(text="Erro: Selecione uma pasta destino", foreground="red")
            return

        total_relogios = len(self.tree.get_children())
        if total_relogios == 0:
            self.status_label.config(text="Erro: Nenhum relógio carregado para processar", foreground="red")
            return

        self.status_label.config(text="Iniciando operação...", foreground="blue")
        self.progress_bar["value"] = 0
        self.progress_label.config(text="0%")
        self.root.update()

        try:
            relogios_processados = 0

            for item in self.tree.get_children():
                clock_number = self.tree.item(item)["values"][0]
                IP = self.tree.item(item)["values"][1]
                user = self.tree.item(item)["values"][2]
                password = self.tree.item(item)["values"][3]
                
                def update_status(etapa):
                    self.status_label.config(
                        text=f"Relógio {clock_number} ({relogios_processados + 1}/{total_relogios}): {etapa}",
                        foreground="orange"
                    )
                    self.root.update()
                
                run(clock_number, IP, user, password, pasta, status_callback=update_status)
                relogios_processados += 1
                
                # Atualizar barra de progresso
                progresso_percentual = int((relogios_processados / total_relogios) * 100)
                self.progress_bar["value"] = progresso_percentual
                self.progress_label.config(text=f"{progresso_percentual}%")
                self.root.update()

            self.status_label.config(text="Operação concluída com sucesso!", foreground="green")
            self.progress_bar["value"] = 100
            self.progress_label.config(text="100%")
        except Exception as e:
            self.status_label.config(text=f"Erro: {str(e)}", foreground="red")
            self.progress_bar["value"] = 0
            self.progress_label.config(text="0%")


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()