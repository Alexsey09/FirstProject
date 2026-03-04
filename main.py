from tkinter import *
from tkinter import messagebox


window = Tk()
window.geometry("1920x1080")
window.title("Library")
book = []
y2 = 170


def Create_Account():
    global y2
    global book
    get_login = enter_loin.get()
    get_password = enter_password.get()

    if get_login == "" or get_password == "":
        messagebox.showerror("Пустая строка ввода!!!","Поля для ввода не может быть пустым!")
        return
    elif len(get_password) < 8:
        messagebox.showerror("Пароль слишком слаб" , "Длина пороля не должно быть меньше 8 символов")
        return

    window.destroy()
    new_window = Tk()
    new_window.geometry("1920x1080")
    new_window.title("Главное меню")
 

    # def To_Fix():
    #     fixed = book_list.curselection()

    #     if not fixed:
    #         messagebox.showerror("Книга не выбрана!" , "Выбери книгу для закрепления!")
    #     else:
            
    #         book_list.delete(fixed) 

    #         book_list.insert(0,fixed)

    def Delete_Book():
        remove_name = book_list.curselection()


        if not remove_name:
            messagebox.showerror("Книга не выбрана!" , "Выбери книгу для удаления!!")
        else:
            book_list.delete(remove_name)



    def Add_Book():
        global y2

        add_get = enter_book.get()

        if add_get == "":
            messagebox.showerror("Пустое поле ввода!" ,"Названия книги не может быть пустым!")
            return
        else:
           book_list.insert(END , add_get)

    info_book = Label(new_window , text = "Введите названия книги", font=("Arial",13,"bold"))
    info_book.place(x = 860 , y = 80)

    enter_book = Entry(new_window , width=22 )
    enter_book.place(x = 895 , y = 120)

    add_button = Button(new_window , text = "Add" , bg = "green" , fg = "white", command=Add_Book , width=8)
    add_button.place(x = 1040 , y = 120)

    book_list = Listbox(new_window , width=50 , height=15 , font=("Ariel" , 15 , "bold"))
    book_list.place(x = 780, y = 200)

    
    button_delete  = Button(new_window , text= "Remove" , bg = "red" , fg = "white", command=Delete_Book)
    button_delete.place(x = 1040 , y = 150)

        
    # button_fix = Button(new_window , text="Fix Message" , bg = "#E3CF57", fg = "white" , command=To_Fix)
    # button_fix.place(x = 1111,  y=120)


    new_window.mainloop()

info_create = Label(window , text = "Создайте учетную запись", font=("Arial",13,"bold"))
info_create.place(x = 860 , y = 80)


create_login = Label(window , text = "Введите логин", font = ("Arial",13)) 
create_login.place(x = 900 , y = 120)


enter_loin = Entry(window, width=22)
enter_loin.place(x = 895 , y = 150)


create_password = Label(window, text = "Введите пароль", font = ("Arial",13))
create_password.place(x = 900, y = 180)


enter_password = Entry(window,width=22)
enter_password.place(x = 895 , y = 210)


button_create = Button(window, text = "Создать" , bg = "green" , fg = "white" , width= 13, command=Create_Account)
button_create.place(x = 908 , y = 250 )


window.mainloop()