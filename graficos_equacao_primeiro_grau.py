import tkinter as tk
from sympy import symbols, Eq, solve, parse_expr
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Definindo variáveis simbólicas
x, y = symbols('x y')

# Função para interpretar equações e isolar y
def interpretar_equacao(entrada):
    if "=" in entrada:
        lado_esq, lado_dir = entrada.split("=")
        expr_esq = parse_expr(lado_esq.strip())
        expr_dir = parse_expr(lado_dir.strip())

        # Verifica se há 'y' em algum dos lados
        if 'y' in lado_esq or 'y' in lado_dir:
            equacao = Eq(expr_esq, expr_dir)
            y_expr = solve(equacao, y)[0]  # Isola y
            return y_expr
        else:
            raise ValueError("A equação precisa conter a variável y.")
    else:
        # Assume que já está na forma y = expressão
        return parse_expr(entrada.strip())

# Função para desenhar o gráfico
def desenhar_grafico():
    entrada = campo_equacao.get()

    try:
        y_expr = interpretar_equacao(entrada)

        # Gerar valores para x e calcular y
        x_vals = np.linspace(-10, 10, 400)
        y_vals = [y_expr.subs(x, val) for val in x_vals]

        # Intercepto e raiz
        intercepto_y = y_expr.subs(x, 0)
        raiz_x = solve(Eq(y_expr, 0), x)[0]

        # Limpar gráfico anterior
        ax.clear()
        ax.plot(x_vals, y_vals, label=f"y = {y_expr}", color='blue')
        ax.axhline(0, color='gray', linewidth=0.5)
        ax.axvline(0, color='gray', linewidth=0.5)

        # Marcar intercepto
        ax.plot(0, intercepto_y, 'ro', label=f"Intercepto (0, {intercepto_y})")

        # Marcar raiz
        ax.plot(raiz_x, 0, 'go', label=f"Raiz ({raiz_x}, 0)")

        ax.legend()
        ax.grid(True)

        # Atualizar canvas
        canvas.draw()

        resultado_var.set(f"Intercepto: y = {intercepto_y}\nRaiz: x = {raiz_x}")
    except Exception as e:
        resultado_var.set("Erro ao interpretar a equação. Use x e y corretamente.")

# Interface gráfica
janela = tk.Tk()
janela.title("Gráfico de Equação do 1º Grau")

tk.Label(janela, text="Digite a equação (ex: y = 2*x + 5 ou 2*x + 3 = y - 5)", font=("Arial", 12)).pack(pady=10)
campo_equacao = tk.Entry(janela, width=40)
campo_equacao.pack()

tk.Button(janela, text="Gerar Gráfico", command=desenhar_grafico).pack(pady=10)

resultado_var = tk.StringVar()
tk.Label(janela, textvariable=resultado_var, font=("Arial", 12)).pack(pady=5)

# Área do gráfico
fig, ax = plt.subplots(figsize=(5, 4))
canvas = FigureCanvasTkAgg(fig, master=janela)
canvas.get_tk_widget().pack()

janela.mainloop()