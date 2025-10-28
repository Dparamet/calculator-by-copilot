import tkinter as tk
from tkinter import ttk


class Calculator(tk.Tk):
	def __init__(self):
		super().__init__()
		self.title("Calculator")
		self.resizable(False, False)
		self._create_widgets()

	def _create_widgets(self):
		self.display_var = tk.StringVar()

		display = ttk.Entry(self, textvariable=self.display_var, justify='right', font=('Segoe UI', 20))
		display.grid(row=0, column=0, columnspan=4, sticky='nsew', padx=8, pady=8)

		btn_specs = [
			('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
			('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
			('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
			('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
		]

		for (text, r, c) in btn_specs:
			action = (lambda t=text: self._on_button(t))
			b = ttk.Button(self, text=text, command=action)
			b.grid(row=r, column=c, ipadx=10, ipady=10, padx=4, pady=4, sticky='nsew')

		equals = ttk.Button(self, text='=', command=self._evaluate)
		equals.grid(row=5, column=0, columnspan=4, sticky='nsew', padx=8, pady=(0,8), ipady=10)

		# configure grid weights
		for i in range(6):
			self.rowconfigure(i, weight=1)
		for j in range(4):
			self.columnconfigure(j, weight=1)

		# keyboard bindings
		self.bind('<Return>', lambda e: self._evaluate())
		self.bind('<BackSpace>', lambda e: self._backspace())
		for key in '0123456789.+-*/':
			self.bind(key, lambda e, k=key: self._on_button(k))

	def _on_button(self, char: str):
		if char == 'C':
			self.display_var.set('')
			return
		current = self.display_var.get()
		self.display_var.set(current + char)

	def _backspace(self):
		v = self.display_var.get()
		self.display_var.set(v[:-1])

	def _evaluate(self):
		expr = self.display_var.get().strip()
		if not expr:
			return
		try:
			# Evaluate safely by restricting builtins — here we use eval but limit globals/local
			result = eval(expr, {'__builtins__': None}, {})
			self.display_var.set(str(result))
		except Exception:
			self.display_var.set('Error')


def main():
	app = Calculator()
	app.mainloop()


if __name__ == '__main__':
	main()

