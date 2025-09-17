from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk    
from tkinter import messagebox
import mysql.connector

def main():
    win = Tk()
    app = Login_Window(win)
    win.mainloop()

class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1550x800+0+0")

        # bg image
        self.bg = ImageTk.PhotoImage(file=r"\hotel\images\sky.png")
        self.bg = Image.open(r"\hotel\images\sky.png")
        self.bg = self.bg.resize((1550, 800), Image.Resampling.LANCZOS)
        self.bg = ImageTk.PhotoImage(self.bg)

        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)
#===================frame========================
        frame = Frame(self.root, bg="gray")
        frame.place(x=610, y=170, width=340, height=450)

        img1 = Image.open(r"\hotel\images\logo.png")
        img1 = img1.resize((100, 100), Image.Resampling.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        lblimg1 = Label(image=self.photoimage1, bg="white", borderwidth=0)
        lblimg1.place(x=730, y=175, width=100, height=100)

        get_str = Label(frame, text="Get Started", font=("times new roman", 20, "bold"), fg="black", bg="gray")
        get_str.place(x=95, y=100)

        # Username
        username = lbl = Label(frame, text="Username", font=("times new roman", 15, "bold"), fg="white", bg="gray")
        username.place(x=70, y=155)

        self.txtuser = ttk.Entry(frame, font=("times new roman", 15))
        self.txtuser.place(x=40, y=180, width=270)

        # Password
        password = lbl = Label(frame, text="Password", font=("times new roman", 15, "bold"), fg="white", bg="gray")
        password.place(x=70, y=225)

        self.txtpass = ttk.Entry(frame, font=("times new roman", 15))
        self.txtpass.place(x=40, y=250, width=270)

        # Icons
        img2 = Image.open(r"\hotel\images\logo.png")
        img2 = img2.resize((25, 25), Image.Resampling.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        lblimg2 = Label(image=self.photoimage2, bg="white", borderwidth=0)
        lblimg2.place(x=650, y=323, width=25, height=25)

        img3 = Image.open(r"\hotel\images\pass.png")
        img3 = img3.resize((25, 25), Image.Resampling.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        lblimg3 = Label(image=self.photoimage3, bg="black", borderwidth=0)
        lblimg3.place(x=650, y=390, width=25, height=25)

        # Login Button
        loginbtn = Button(frame, command=self.login, text="Login", font=("times new roman", 15, "bold"),
                          bd=3, relief=RIDGE, bg="red", fg="white", cursor="hand2",
                          activeforeground="white", activebackground="red")
        loginbtn.place(x=110, y=300, width=120, height=35)

        # Register Button
        registerbtn = Button(frame, text="New user register", command=self.register_window,
                             font=("times new roman", 10, "bold"), borderwidth=0, bg="gray",
                             fg="white", cursor="hand2", activeforeground="white", activebackground="gray")
        registerbtn.place(x=15, y=350, width=160)

        # Forget Password Button
        passwordbtn = Button(frame, text="Forget password", command=self.forgot_password_window,
                             font=("times new roman", 10, "bold"), borderwidth=0, bg="gray",
                             fg="white", cursor="hand2", activeforeground="white", activebackground="gray")
        passwordbtn.place(x=10, y=370, width=160)

    def register_window(self):
        self.new_window = Toplevel(self.root)
        # You can insert registration window code here

    def login(self):
        if self.txtuser.get() == "" or self.txtpass.get() == "":
            messagebox.showerror("Error", "All fields are required", parent=self.root)
        elif self.txtuser.get() == "never" and self.txtpass.get() == "12345":
            messagebox.showinfo("Successful", f"Welcome {self.txtuser.get()}", parent=self.root)
        else:
            conn = mysql.connector.connect(
                host='localhost',
                user='root',
                password='jahin123',
                database='management'
            )
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM register WHERE email=%s AND password=%s",
                              (self.txtuser.get(), self.txtpass.get()))
            row = my_cursor.fetchone()
            if row is None:
                messagebox.showinfo("Error", "Invalid Username & Password")
            else:
                open_main = messagebox.askyesno("YesNo", "Go To Main Page")
                if open_main > 0:
                    self.new_window = Toplevel(self.root)
                    # Project insertion window here
                else:
                    if not open_main:
                        return
            conn.commit()
            conn.close()

    # Reset password
    def reset_password(self):
        if self.combo_security_Q.get() == "Select":
            messagebox.showerror("Error", "Select the security question", parent=self.root2)
        elif self.txt_security_A.get() == "":
            messagebox.showerror("Error", "Enter the security answer", parent=self.root2)
        elif self.txt_new_password.get() == "":
            messagebox.showerror("Error", "Enter the new password", parent=self.root2)
        else:
            conn = mysql.connector.connect(
                host='localhost',
                user='root',
                password='jahin123',
                database='management'
            )
            my_cursor = conn.cursor()
            query = "SELECT * FROM register WHERE email=%s AND securityQ=%s AND securityA=%s"
            value = (self.txtuser.get(), self.combo_security_Q.get(), self.txt_security_A.get())
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            if row is None:
                messagebox.showerror("Error", "Please enter the correct security question/answer", parent=self.root2)
            else:
                my_cursor.execute("UPDATE register SET password=%s WHERE email=%s",
                                  (self.txt_new_password.get(), self.txtuser.get()))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Your password has been reset, please login with new password", parent=self.root2)
                self.root2.destroy()

    # Forgot password
    def forgot_password_window(self):
        if self.txtuser.get() == "":
            messagebox.showerror("Error", "Please enter the email to reset your password")
        else:
            conn = mysql.connector.connect(
                host='localhost',
                user='root',
                password='jahin123',
                database='management'
            )
            my_cursor = conn.cursor()
            query = "SELECT * FROM register WHERE email=%s"
            value = (self.txtuser.get(),)
            my_cursor.execute(query, value)
            row = my_cursor.fetchone()
            if row is None:
                messagebox.showerror("Error", "Please enter valid email")
            else:
                conn.close()
                self.root2 = Toplevel()
                self.root2.title("Forget Password")
                self.root2.geometry("340x450+610+170")

                l = Label(self.root2, text="Forget Password", font=("times new roman", 20, "bold"), fg="red", bg="white")
                l.place(x=0, y=10, relwidth=1)

                security_Q = Label(self.root2, text="Select Security Question", font=("times new roman", 15, "bold"), bg="white", fg="gray")
                security_Q.place(x=50, y=80)

                self.combo_security_Q = ttk.Combobox(self.root2, font=("times new roman", 13), state="readonly")
                self.combo_security_Q["values"] = ("Select", "Your Birth Place", "Your Best Friend", "Your Pet Name")
                self.combo_security_Q.place(x=50, y=110, width=250)
                self.combo_security_Q.current(0)

                security_A = Label(self.root2, text="Security Answer", font=("times new roman", 15, "bold"), bg="white", fg="gray")
                security_A.place(x=50, y=150)

                self.txt_security_A = ttk.Entry(self.root2, font=("times new roman", 15))
                self.txt_security_A.place(x=50, y=180, width=250)

                new_password = Label(self.root2, text="New Password", font=("times new roman", 15, "bold"), bg="white", fg="gray")
                new_password.place(x=50, y=220)

                self.txt_new_password = ttk.Entry(self.root2, font=("times new roman", 15))
                self.txt_new_password.place(x=50, y=250, width=250)

                btn = Button(self.root2, command=self.reset_password, text="Reset", font=("times new roman", 15, "bold"), bg="green", fg="white")
                btn.place(x=100, y=290)

if __name__ == "__main__":
    main()
