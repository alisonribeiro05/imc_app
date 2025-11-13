import tkinter as tk
from tkinter import ttk, messagebox, Tk


def calcular_imc():

    try:

        nome = entry_nome.get()

        altura_cm = float(entry_altura.get().replace(',', '.'))
        peso_kg = float(entry_peso.get().replace(',', '.'))


        altura_m = altura_cm / 100.0
        imc = peso_kg / (altura_m ** 2)

        if imc < 18.5:
            classificacao = "Magreza"
        elif 18.5 <= imc <= 24.9:
            classificacao = "Peso Normal"
        elif 25.0 <= imc <= 29.9:
            classificacao = "Sobrepeso"
        elif 30.0 <= imc <= 39.9:
            classificacao = "Obesidade"
        else:
            classificacao = "Obesidade Grave"

        resultado_texto = (
            f"Paciente: {nome}\n"
            f"IMC Calculado: {imc:.2f} kg/m²\n"
            f"Classificação: {classificacao}"
        )

        text_resultado.config(state=tk.NORMAL)
        text_resultado.delete("1.0", tk.END)
        text_resultado.insert(tk.END, resultado_texto)
        text_resultado.config(state=tk.DISABLED)

    except ValueError:
        messagebox.showerror("Erro de Entrada", "Por favor, insira valores numéricos válidos para Altura e Peso.")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")


def reiniciar_campos():
    entry_nome.delete(0, tk.END)
    entry_altura.delete(0, tk.END)
    entry_peso.delete(0, tk.END)


    text_resultado.config(state=tk.NORMAL)
    text_resultado.delete("1.0", tk.END)
    text_resultado.config(state=tk.DISABLED)


def sair_aplicacao():


    janela.quit()


janela: Tk = tk.Tk()
janela.title("Cálculo do IMC - Índice de Massa Corporal")


frame_principal = ttk.Frame(janela, padding="10")
frame_principal.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))


label_nome = ttk.Label(frame_principal, text="Nome do Paciente:")
label_nome.grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)
entry_nome = ttk.Entry(frame_principal, width=50)
entry_nome.grid(row=0, column=1, columnspan=3, sticky=(tk.W, tk.E), pady=5, padx=5)


label_altura = ttk.Label(frame_principal, text="Altura (cm):")
label_altura.grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
entry_altura = ttk.Entry(frame_principal, width=15)
entry_altura.grid(row=1, column=1, sticky=tk.W, pady=5, padx=5)


label_peso = ttk.Label(frame_principal, text="Peso (Kg):")
label_peso.grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
entry_peso = ttk.Entry(frame_principal, width=15)
entry_peso.grid(row=2, column=1, sticky=tk.W, pady=5, padx=5)




label_resultado_titulo = ttk.Label(frame_principal, text="Resultado", anchor=tk.CENTER)
label_resultado_titulo.grid(row=1, column=2, columnspan=2, sticky=(tk.W, tk.E), pady=5, padx=5)


text_resultado = tk.Text(frame_principal, height=5, width=30, wrap=tk.WORD)
text_resultado.grid(row=2, column=2, columnspan=2, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
text_resultado.config(state=tk.DISABLED)


button_calcular = ttk.Button(frame_principal, text="Calcular", command=calcular_imc)
button_calcular.grid(row=4, column=0, sticky=(tk.W, tk.E), padx=5, pady=10)

button_reiniciar = ttk.Button(frame_principal, text="Reiniciar", command=reiniciar_campos)
button_reiniciar.grid(row=4, column=1, sticky=(tk.W, tk.E), padx=5, pady=10)

button_sair = ttk.Button(frame_principal, text="Sair", command=sair_aplicacao)
button_sair.grid(row=4, column=3, sticky=(tk.W, tk.E), padx=5, pady=10)


frame_principal.grid_columnconfigure(1, weight=1)
frame_principal.grid_columnconfigure(2, weight=1)


if __name__ == "__main__":
    janela.mainloop()