from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import sqlite3

conn = sqlite3.connect('clothes.db')
cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS clothes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    size TEXT,
    color TEXT,
    quantity INT,
    price REAL
);
""")
conn.commit()


def show_data():
  for row in table.get_children():
    table.delete(row)

  cursor.execute("SELECT * FROM clothes;")
  results = cursor.fetchall()

  for row in results:
    table.insert('', END, values=row)


def add_data():
  name = entry_name.get()
  category = entry_category.get()
  size = entry_size.get()
  color = entry_color.get()
  quantity = entry_quantity.get()
  price = entry_price.get()

  if not (name and category and size and color and quantity and price):
    messagebox.showwarning('Ошибка!', 'Поля не должны быть пустыми!')
    return

  try:
    cursor.execute(
        """INSERT INTO clothes(name, category, size, color, quantity, price)
                    VALUES(?, ?, ?, ?, ?, ?);""",
        (name, category, size, color, int(quantity), float(price)),
    )
    conn.commit()
    show_data()
    clear_fields()
  except ValueError:
    messagebox.showerror('Ошибка!', 'Нельзя писать буквы в числовые поля!')


def delete_selected():
  selected_row = table.selection()

  if not selected_row:
    messagebox.showwarning(
        'Внимание!', 'Выберите запись в таблице для удаления!'
    )
    return

  if messagebox.askyesno(
      'Подтверждение', 'Вы уверены, что хотите удалить выбранный товар?'
  ):
    for item in selected_row:
      values = table.item(item, 'values')
      item_id = values[0]
      cursor.execute('DELETE FROM clothes WHERE id = ?;', (item_id,))

    conn.commit()
    show_data()


def clear_fields():
  entry_name.delete(0, END)
  entry_category.delete(0, END)
  entry_size.delete(0, END)
  entry_color.delete(0, END)
  entry_quantity.delete(0, END)
  entry_price.delete(0, END)





window = Tk()
window.title("Одежда")
window.geometry("600x600")


style = ttk.Style()
style.theme_use('default')
style.configure('Treeview', font=('DejaVu Sans', 13), rowheight=35)
style.configure('Treeview.Heading', font=('DejaVu Sans', 13, 'bold'))

font_label = ('DejaVu Sans', 14)
font_entry = ('DejaVu Sans', 14)
font_button = ('DejaVu Sans', 14, 'bold')

window.grid_columnconfigure(0, weight=1)
window.grid_columnconfigure(1, weight=3)
window.grid_rowconfigure(7, weight=1)

label_name = Label(window, text='Название', font=font_label)
label_category = Label(window, text='Категория', font=font_label)
label_size = Label(window, text='Размер', font=font_label)
label_color = Label(window, text='Цвет', font=font_label)
label_quantity = Label(window, text='Количество', font=font_label)
label_price = Label(window, text='Цена (руб.)', font=font_label)

entry_name = Entry(window, font=font_entry)
entry_category = Entry(window, font=font_entry)
entry_size = Entry(window, font=font_entry)
entry_color = Entry(window, font=font_entry)
entry_quantity = Entry(window, font=font_entry)
entry_price = Entry(window, font=font_entry)

label_name.grid(row=0, column=0, sticky=W, padx=15, pady=6)
entry_name.grid(row=0, column=1, sticky=EW, padx=15, pady=6)

label_category.grid(row=1, column=0, sticky=W, padx=15, pady=6)
entry_category.grid(row=1, column=1, sticky=EW, padx=15, pady=6)

label_size.grid(row=2, column=0, sticky=W, padx=15, pady=6)
entry_size.grid(row=2, column=1, sticky=EW, padx=15, pady=6)

label_color.grid(row=3, column=0, sticky=W, padx=15, pady=6)
entry_color.grid(row=3, column=1, sticky=EW, padx=15, pady=6)

label_quantity.grid(row=4, column=0, sticky=W, padx=15, pady=6)
entry_quantity.grid(row=4, column=1, sticky=EW, padx=15, pady=6)

label_price.grid(row=5, column=0, sticky=W, padx=15, pady=6)
entry_price.grid(row=5, column=1, sticky=EW, padx=15, pady=6)

button_add = Button(
    window, text='Добавить', command=add_data, font=font_button
)
button_clear = Button(
    window, text='Очистить', command=clear_fields, font=font_button
)

button_add.grid(
    row=6, column=0, padx=15, pady=15, ipadx=10, ipady=5, sticky=EW
)
button_clear.grid(
    row=6, column=1, padx=15, pady=15, ipadx=10, ipady=5, sticky=EW
)

frame_table = Frame(window)
frame_table.grid(row=7, column=0, columnspan=2, sticky=NSEW, padx=15, pady=10)

frame_table.grid_columnconfigure(0, weight=1)
frame_table.grid_rowconfigure(0, weight=1)

columns = ('id', 'name', 'category', 'size', 'color', 'quantity', 'price')
table = ttk.Treeview(frame_table, columns=columns, show='headings', height=6)

table.heading('id', text='ID')
table.heading('name', text='Название')
table.heading('category', text='Категория')
table.heading('size', text='Размер')
table.heading('color', text='Цвет')
table.heading('quantity', text='Кол-во')
table.heading('price', text='Цена')

table.column('id', width=50, minwidth=40, anchor=CENTER)
table.column('name', width=180, minwidth=120)
table.column('category', width=140, minwidth=90)
table.column('size', width=80, minwidth=60, anchor=CENTER)
table.column('color', width=100, minwidth=70)
table.column('quantity', width=80, minwidth=60, anchor=CENTER)
table.column('price', width=100, minwidth=70, anchor=E)

scrollbar = Scrollbar(frame_table, orient=VERTICAL, command=table.yview)
table.configure(yscrollcommand=scrollbar.set)

table.grid(row=0, column=0, sticky=NSEW)
scrollbar.grid(row=0, column=1, sticky=NS)

button_delete = Button(
    window,
    text='Удалить выделенное',
    command=delete_selected,
    font=font_button,
    bg='#ff6666',
)
button_delete.grid(
    row=8, column=0, columnspan=2, padx=15, pady=10, ipadx=10, ipady=5, sticky=EW
)

show_data()

window.update_idletasks()

window.mainloop()

conn.close()
