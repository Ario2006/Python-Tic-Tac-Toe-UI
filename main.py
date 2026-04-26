import random
import threading
import time
import tkinter as tk
from tkinter.ttk import Style, Progressbar
from PIL import ImageTk, Image
import configparser

#Game Variables
global bg_color, fg_color, stop, parser
game_mode = "AIVP"
parser = configparser.ConfigParser()
parser.read("config.ini")
stop = False
bg_color = parser.get("colors", "bg_color")
fg_color = parser.get("colors", "fg_color")
MODE = parser.get("theme", "mode")

#Root Functions
def end():
    print("--[App Closed]--")
    win.destroy()

def empty(event):
    pass

#Start-Screen Functions
def load():
    threading.Thread(target = logo_anim).start()
    print("[Loading: Start]")
    Loading_Label.config(text = "Loading Game")
    for i in range(1,251):
        Loading_Bar.config(value = i/2.5)
        Loading_percent.config(text = f"({i/2.5}%)")
        win.update()
        time.sleep(random.randint(1, 5)/100)
    print("[Loading: Complete]")
    change_screen()

def change_screen():
    time.sleep(1)
    global stop
    stop = True
    print("[Switched to Menu Screen]\n[GAME: AIVP]")
    canvas1.destroy()
    canvas2.place(relwidth = 1, relheight = 1)
    btnAIVP.place(relx = 0.5, rely = 0.5, relwidth = 1, relheight = 1, height = -4, anchor = "center")
    btnPVP.place(relx = -0.5, rely = 0.5, relwidth = 1, relheight = 1, height = -4, anchor = "center")

#Menu-Functions
def logo_anim():
    animl_label.config(bg = bg_color)
    while stop == False:
        for fr in range(2, 41):
            if stop == False:
                img = ImageTk.PhotoImage(Image.open("images/animl frames/frame %d.png" %fr).resize((150, 150)))
                if stop == False:
                    animl_label.config(image = img)
                else: continue
                win.update()
                time.sleep(0.02)
            else: break

def mode_anim():
    print("[Changing Theme]")
    parser.read("config.ini")
    MODE = parser.get("theme", "mode")

    if MODE == "dark_mode":
        print("[Theme set: Light]")
        parser.set("theme", "mode", "light_mode")
        parser.set("colors", "bg_color", "#F0F0F0")
        parser.set("colors", "fg_color", "#000033")
        with open("config.ini", "w") as configfile:
            parser.write(configfile)
        bg_color = parser.get("colors", "bg_color")
        fg_color = parser.get("colors", "fg_color")
        MODE = parser.get("theme", "mode")
        Logo_image.config(bg = bg_color)
        m_label.config(bg = bg_color, fg = fg_color)
        m_button.config(bg = bg_color, activebackground = bg_color)
        canvas2.config(background = bg_color)
        choose_label.config(bg = bg_color, fg = fg_color)
        c_label.config(bg = bg_color, fg = fg_color)
        btnAIVP.config(bg = bg_color, fg = fg_color)
        btnPVP.config(bg = bg_color, fg = fg_color)
        btn_frame.config(bg = "#373737")
        lt_btn.config(activebackground = bg_color, bg = bg_color, image = lt_arrow_b)
        rt_btn.config(activebackground = bg_color, bg = bg_color, image = rt_arrow_b)
        mode_l1.config(bg = bg_color)
        mode_l2.config(bg = bg_color)
        mode_frame.config(bg = bg_color)
        go_btn.config(bg = bg_color, activebackground = bg_color)
        m_label.config(text = "")
        outline_label.config(image = outline_l)
        for fr in range(2, 29):
            im = ImageTk.PhotoImage(Image.open("images/mode frames/lf %d.png" %fr).resize((wid//3, hgt//3)))
            m_button.config(image = im)
            win.update()
            time.sleep(0.03)
            m_label.config(text = "Light")
        m_button.config(image = light)
        canvas4.config(bg = bg_color)
        outline_label.config(bg = bg_color,)
        back_btn.config(bg = bg_color, activebackground = bg_color, image = back_l)
        outline1.config(bg = bg_color, image = outline1_img_l)
        outline2.config(bg = bg_color, image = outline2_img_l)
        outline3.config(bg = bg_color, image = outline3_img_l)
        outline4.config(bg = bg_color, image = outline4_img_l)
        outline5.config(bg = bg_color, image = outline5_img_l)
        outline6.config(bg = bg_color, image = outline6_img_l)
        outline7.config(bg = bg_color, image = outline7_img_l)
        outline8.config(bg = bg_color, image = outline8_img_l)
        outline9.config(bg = bg_color, image = outline9_img_l)

    elif MODE == "light_mode":
        print("[Theme set: Dark]")
        parser.set("theme", "mode", "dark_mode")
        parser.set("colors", "bg_color", "#1F1F1F")
        parser.set("colors", "fg_color", "#F0F0F0")
        with open("config.ini", "w") as configfile:
            parser.write(configfile)
        bg_color = parser.get("colors", "bg_color")
        fg_color = parser.get("colors", "fg_color")
        MODE = parser.get("theme", "mode")
        Logo_image.config(bg = bg_color)
        m_label.config(bg = bg_color, fg = fg_color)
        m_button.config(bg = bg_color, activebackground = bg_color)
        canvas2.config(background = bg_color)
        choose_label.config(bg = bg_color, fg = fg_color)
        c_label.config(bg = bg_color, fg = fg_color)
        btnAIVP.config(bg = bg_color, fg = fg_color)
        btnPVP.config(bg = bg_color, fg = fg_color)
        btn_frame.config(bg = "#D6D6D6")
        lt_btn.config(activebackground = bg_color, bg = bg_color, image = lt_arrow_w)
        rt_btn.config(activebackground = bg_color, bg = bg_color, image = rt_arrow_w)
        mode_l1.config(bg = bg_color)
        mode_l2.config(bg = bg_color)
        mode_frame.config(bg = bg_color)
        go_btn.config(bg = bg_color, activebackground = bg_color)
        m_label.config(text = "")
        outline_label.config(image = outline_d)
        for fr in range(2, 35):
            im = ImageTk.PhotoImage(Image.open("images/mode frames/df %d.png" %fr).resize((wid//3, hgt//3)))
            m_button.config(image = im)
            win.update()
            time.sleep(0.03)
            m_label.config(text = "Dark")
        m_button.config(image = dark)
        canvas4.config(bg = bg_color)
        outline_label.config(bg = bg_color)
        back_btn.config(bg = bg_color, activebackground = bg_color, image = back_d)
        outline1.config(bg = bg_color, image = outline1_img_d)
        outline2.config(bg = bg_color, image = outline2_img_d)
        outline3.config(bg = bg_color, image = outline3_img_d)
        outline4.config(bg = bg_color, image = outline4_img_d)
        outline5.config(bg = bg_color, image = outline5_img_d)
        outline6.config(bg = bg_color, image = outline6_img_d)
        outline7.config(bg = bg_color, image = outline7_img_d)
        outline8.config(bg = bg_color, image = outline8_img_d)
        outline9.config(bg = bg_color, image = outline9_img_d)

def play():
    go_btn.bind('<Leave>', empty)
    win.update()
    time.sleep(0.02)
    for i in range(1, 11):
        canvas2.place_configure(relx = -(i/10))
        canvas4.place(relx = 1-(i/10), relwidth = 1, relheight = 1)
        win.update()
        time.sleep(0.01)
    go_btn.bind('<Leave>', go_btn_leave)
    go_btn.config(image = go_btn_img)
    win.update()
    canvas2.place_forget()

def l_btn_enter(event):
    parser.read("config.ini")
    MODE = parser.get("theme", "mode")
    if MODE == "light_mode":
        lt_btn.config(image = Lt_arrow_b)
    else:
        lt_btn.config(image = Lt_arrow_w)

def l_btn_leave(event):
    parser.read("config.ini")
    MODE = parser.get("theme", "mode")
    if MODE == "light_mode":
        lt_btn.config(image = lt_arrow_b)
    else:
        lt_btn.config(image = lt_arrow_w)

def r_btn_enter(event):
    parser.read("config.ini")
    MODE = parser.get("theme", "mode")
    if MODE == "light_mode":
        rt_btn.config(image = Rt_arrow_b)
    else:
        rt_btn.config(image = Rt_arrow_w)

def r_btn_leave(event):
    parser.read("config.ini")
    MODE = parser.get("theme", "mode")
    if MODE == "light_mode":
        rt_btn.config(image = rt_arrow_b)
    else:
        rt_btn.config(image = rt_arrow_w)

def l_click():
    global game_mode
    if "A" in game_mode:
        print("[GAME: PVP]")
        game_mode = "PVP"
        btnPVP.place_configure(relx = 1.5)
        mode_l2.place_configure(rely = 1.5)
        for i in range(1, 6):
            btnAIVP.place_configure(relx =  (0.5-i*0.2))
            mode_l1.place_configure(rely =  (0.5-i*0.2))
            btnPVP.place_configure(relx = (1.5-i*0.2))
            mode_l2.place_configure(rely = (1.5-i*0.2))
            win.update()
            time.sleep(0.04)
        btnAIVP.place_configure(relx =  1.5)
        mode_l1.place_configure(rely =  1.5)
    else:
        print("[GAME: AIVP]")
        game_mode = "AIVP"
        btnAIVP.place_configure(relx = 1.5)
        mode_l1.place_configure(rely = 1.5)
        for i in range(1, 6):
            btnPVP.place_configure(relx =  (0.5-i*0.2))
            mode_l2.place_configure(rely =  (0.5-i*0.2))
            btnAIVP.place_configure(relx = (1.5-i*0.2))
            mode_l1.place_configure(rely = (1.5-i*0.2))
            win.update()
            time.sleep(0.04)
        btnPVP.place_configure(relx =  1.5)
        mode_l2.place_configure(rely =  1.5)

def r_click():
    global game_mode
    if "A" in game_mode:
        print("[GAME: PVP]")
        game_mode = "PVP"
        btnPVP.place_configure(relx = -0.5)
        mode_l2.place_configure(rely = -0.5)
        for i in range(1, 6):
            btnAIVP.place_configure(relx = (0.5+i*0.2))
            mode_l1.place_configure(rely = (0.5+i*0.2))
            btnPVP.place_configure(relx = ((-0.5)+i*0.2))
            mode_l2.place_configure(rely = ((-0.5)+i*0.2))
            win.update()
            time.sleep(0.04)
        btnAIVP.place_configure(relx = -0.5)
        mode_l1.place_configure(rely = -0.5)
    else:
        print("[GAME: AIVP]")
        game_mode = "AIVP"
        btnAIVP.place_configure(relx = -0.5)
        mode_l1.place_configure(rely = -0.5)
        for i in range(1, 6):
            btnPVP.place_configure(relx = (0.5+i*0.2))
            mode_l2.place_configure(rely = (0.5+i*0.2))
            btnAIVP.place_configure(relx = ((-0.5)+i*0.2))
            mode_l1.place_configure(rely = ((-0.5)+i*0.2))
            win.update()
            time.sleep(0.04)
        btnPVP.place_configure(relx = -0.5)
        mode_l2.place_configure(rely = -0.5)

def go_btn_enter(event):
    for frame in range(1, 36, 2):
        img = ImageTk.PhotoImage(Image.open("images/play_btn_anim frames/frame_%s.png"%frame).resize((115, 46)))
        go_btn.config(image = img)
        win.update()
        time.sleep(0.01)
    go_btn.config(image = go_btn_img_wide)
    win.update()


def go_btn_leave(event):
    for frame in range(35, 46, 2):
        img = ImageTk.PhotoImage(Image.open("images/play_btn_anim frames/frame_%s.png"%frame).resize((115, 46)))
        go_btn.config(image = img)
        win.update()
        time.sleep(0.01)
    go_btn.config(image = go_btn_img)
    win.update()

#Game Functions
def go_back():
    win.update()
    time.sleep(0.3)
    print("[Return: Back]")
    for i in range(1, 11):
        canvas4.place_configure(relx = (i/10))
        canvas2.place(relx = -1+(i/10), relwidth = 1, relheight = 1)
        win.update()
        time.sleep(0.01)


#defining App window
win = tk.Tk()
scr_w = int((win.winfo_screenwidth()) - (win.winfo_screenwidth()//4))
scr_h = int((win.winfo_screenheight()) - ((win.winfo_screenheight())//4))
scr_x = int((win.winfo_screenwidth()//2) - (scr_w//2))
scr_y = int((win.winfo_screenheight()//2) - (scr_h//2))
win.title("Tic-Tac-Toe")
win.protocol("WM_DELETE_WINDOW", end)
win.state("zoomed")
win.geometry("{}x{}+{}+{}".format(scr_w, scr_h, scr_x, scr_y))
win.minsize(600, 500)
win.after(0, load)

#Images
logo1 = ImageTk.PhotoImage((Image.open('images/logo.png')).resize((80, 80)))
m1 = Image.open('images/b1.png')
m1w, m1h = m1.size[0], m1.size[1]
m1 = ImageTk.PhotoImage(m1.resize((int(m1w/3.5), int(m1h/3.5))))
m2 = Image.open('images/b2.png')
m2w, m2h = m2.size[0], m2.size[1]
m2 = ImageTk.PhotoImage(m2.resize((int(m2w/3.5), int(m2h/3.5))))
but = Image.open('images/light.png')
but2 = Image.open('images/dark.png')
wid, hgt = but.size[0], but.size[1]
light = ImageTk.PhotoImage(but.resize((wid//3, hgt//3)))
dark = ImageTk.PhotoImage(but2.resize((wid//3, hgt//3)))
outline_l = ImageTk.PhotoImage(Image.open("images/outline_l.png").resize((450, 450)))
outline_d = ImageTk.PhotoImage(Image.open("images/outline_d.png").resize((450, 450)))
outline1_img_l = ImageTk.PhotoImage(Image.open("images/lm/1.png").resize((109, 109)))
outline2_img_l = ImageTk.PhotoImage(Image.open("images/lm/2.png").resize((109, 109)))
outline3_img_l = ImageTk.PhotoImage(Image.open("images/lm/3.png").resize((109, 109)))
outline4_img_l = ImageTk.PhotoImage(Image.open("images/lm/4.png").resize((109, 109)))
outline5_img_l = ImageTk.PhotoImage(Image.open("images/lm/5.png").resize((109, 109)))
outline6_img_l = ImageTk.PhotoImage(Image.open("images/lm/6.png").resize((109, 109)))
outline7_img_l = ImageTk.PhotoImage(Image.open("images/lm/7.png").resize((109, 109)))
outline8_img_l = ImageTk.PhotoImage(Image.open("images/lm/8.png").resize((109, 109)))
outline9_img_l = ImageTk.PhotoImage(Image.open("images/lm/9.png").resize((109, 109)))
outline1_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot1.png").resize((109, 109)))
outline2_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot2.png").resize((109, 109)))
outline3_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot3.png").resize((109, 109)))
outline4_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot4.png").resize((109, 109)))
outline5_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot5.png").resize((109, 109)))
outline6_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot6.png").resize((109, 109)))
outline7_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot7.png").resize((109, 109)))
outline8_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot8.png").resize((109, 109)))
outline9_img_l_Ot = ImageTk.PhotoImage(Image.open("images/lm/Ot9.png").resize((109, 109)))
outline1_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O1.png").resize((109, 109)))
outline2_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O2.png").resize((109, 109)))
outline3_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O3.png").resize((109, 109)))
outline4_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O4.png").resize((109, 109)))
outline5_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O5.png").resize((109, 109)))
outline6_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O6.png").resize((109, 109)))
outline7_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O7.png").resize((109, 109)))
outline8_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O8.png").resize((109, 109)))
outline9_img_l_O = ImageTk.PhotoImage(Image.open("images/lm/O9.png").resize((109, 109)))
outline1_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt1.png").resize((109, 109)))
outline2_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt2.png").resize((109, 109)))
outline3_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt3.png").resize((109, 109)))
outline4_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt4.png").resize((109, 109)))
outline5_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt5.png").resize((109, 109)))
outline6_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt6.png").resize((109, 109)))
outline7_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt7.png").resize((109, 109)))
outline8_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt8.png").resize((109, 109)))
outline9_img_l_Xt = ImageTk.PhotoImage(Image.open("images/lm/Xt9.png").resize((109, 109)))
outline1_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X1.png").resize((109, 109)))
outline2_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X2.png").resize((109, 109)))
outline3_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X3.png").resize((109, 109)))
outline4_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X4.png").resize((109, 109)))
outline5_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X5.png").resize((109, 109)))
outline6_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X6.png").resize((109, 109)))
outline7_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X7.png").resize((109, 109)))
outline8_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X8.png").resize((109, 109)))
outline9_img_l_X = ImageTk.PhotoImage(Image.open("images/lm/X9.png").resize((109, 109)))
outline1_img_d = ImageTk.PhotoImage(Image.open("images/dm/1.png").resize((109, 109)))
outline2_img_d = ImageTk.PhotoImage(Image.open("images/dm/2.png").resize((109, 109)))
outline3_img_d = ImageTk.PhotoImage(Image.open("images/dm/3.png").resize((109, 109)))
outline4_img_d = ImageTk.PhotoImage(Image.open("images/dm/4.png").resize((109, 109)))
outline5_img_d = ImageTk.PhotoImage(Image.open("images/dm/5.png").resize((109, 109)))
outline6_img_d = ImageTk.PhotoImage(Image.open("images/dm/6.png").resize((109, 109)))
outline7_img_d = ImageTk.PhotoImage(Image.open("images/dm/7.png").resize((109, 109)))
outline8_img_d = ImageTk.PhotoImage(Image.open("images/dm/8.png").resize((109, 109)))
outline9_img_d = ImageTk.PhotoImage(Image.open("images/dm/9.png").resize((109, 109)))
outline1_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot1.png").resize((109, 109)))
outline2_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot2.png").resize((109, 109)))
outline3_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot3.png").resize((109, 109)))
outline4_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot4.png").resize((109, 109)))
outline5_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot5.png").resize((109, 109)))
outline6_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot6.png").resize((109, 109)))
outline7_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot7.png").resize((109, 109)))
outline8_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot8.png").resize((109, 109)))
outline9_img_d_Ot = ImageTk.PhotoImage(Image.open("images/dm/Ot9.png").resize((109, 109)))
outline1_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O1.png").resize((109, 109)))
outline2_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O2.png").resize((109, 109)))
outline3_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O3.png").resize((109, 109)))
outline4_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O4.png").resize((109, 109)))
outline5_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O5.png").resize((109, 109)))
outline6_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O6.png").resize((109, 109)))
outline7_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O7.png").resize((109, 109)))
outline8_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O8.png").resize((109, 109)))
outline9_img_d_O = ImageTk.PhotoImage(Image.open("images/dm/O9.png").resize((109, 109)))
outline1_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt1.png").resize((109, 109)))
outline2_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt2.png").resize((109, 109)))
outline3_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt3.png").resize((109, 109)))
outline4_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt4.png").resize((109, 109)))
outline5_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt5.png").resize((109, 109)))
outline6_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt6.png").resize((109, 109)))
outline7_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt7.png").resize((109, 109)))
outline8_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt8.png").resize((109, 109)))
outline9_img_d_Xt = ImageTk.PhotoImage(Image.open("images/dm/Xt9.png").resize((109, 109)))
outline1_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X1.png").resize((109, 109)))
outline2_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X2.png").resize((109, 109)))
outline3_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X3.png").resize((109, 109)))
outline4_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X4.png").resize((109, 109)))
outline5_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X5.png").resize((109, 109)))
outline6_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X6.png").resize((109, 109)))
outline7_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X7.png").resize((109, 109)))
outline8_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X8.png").resize((109, 109)))
outline9_img_d_X = ImageTk.PhotoImage(Image.open("images/dm/X9.png").resize((109, 109)))
back_l =  ImageTk.PhotoImage(Image.open("images/back_l.png").resize((44, 44)))
back_d =  ImageTk.PhotoImage(Image.open("images/back_d.png").resize((44, 44)))
rt_arrow_b = ImageTk.PhotoImage(Image.open("images/arrow_b.png").resize((14, 15)))
Rt_arrow_b = ImageTk.PhotoImage(Image.open("images/arrow_b.png").resize((24, 25)))
rt_arrow_w = ImageTk.PhotoImage(Image.open("images/arrow_w.png").resize((14, 15)))
Rt_arrow_w = ImageTk.PhotoImage(Image.open("images/arrow_w.png").resize((24, 25)))
lt_arrow_b = ImageTk.PhotoImage((Image.open("images/arrow_b.png").resize((14, 15))).rotate(180))
Lt_arrow_b = ImageTk.PhotoImage((Image.open("images/arrow_b.png").resize((24, 25))).rotate(180))
lt_arrow_w = ImageTk.PhotoImage((Image.open("images/arrow_w.png").resize((14, 15))).rotate(180))
Lt_arrow_w = ImageTk.PhotoImage((Image.open("images/arrow_w.png").resize((24, 25))).rotate(180))
go_btn_img = ImageTk.PhotoImage(Image.open("images/play_btn_anim frames/frame_1.png").resize((115, 46)))
go_btn_img_wide = ImageTk.PhotoImage(Image.open("images/play_btn_anim frames/frame_35.png").resize((115, 46)))
win.iconphoto(True, logo1)


#defining tkinter master Theme
style = Style()
style.theme_use("clam")
style.configure("TProgressbar", thickness = "10",background = "#33B5E5", troughcolor = bg_color)

#Start-Screen
canvas1 = tk.Canvas(win, bg = bg_color, highlightthickness=0)
canvas1.place(relwidth = 1, relheight = 1)
frame1 = tk.Frame(canvas1, bg = bg_color)
frame1.place(height = 180, width = 600, relx = 0.5, rely = 0.48, anchor="center")
frame2 = tk.Frame(canvas1, bg = bg_color, highlightthickness=0)
frame2.place(rely = 0.8, relwidth = 1, height=4, width = 2)
animl_label = tk.Label(frame1, bg = bg_color)
animl_label.grid(row = 0, column = 0)
Logo_text1 = tk.Label(frame1, text = "TIC", font = ("Game Of Squids", 40, "bold"), foreground = "#66CCFF", bg = bg_color).grid(row = 0, column = 1)
Logo_text4 = tk.Label(frame1, text = "-", font = ("Teko", 40, "bold"), foreground = fg_color, bg = bg_color).grid(row = 0, column = 2)
Logo_text2 = tk.Label(frame1, text = "TAC", font = ("Game Of Squids", 40, "bold"), foreground = "#66CCFF", bg = bg_color).grid(row = 0, column = 3)
Logo_text5 = tk.Label(frame1, text = "-", font = ("Teko", 40, "bold"), foreground = fg_color, bg = bg_color).grid(row = 0, column = 4)
Logo_text3 = tk.Label(frame1, text = "TOE", font = ("Game Of Squids", 40, "bold"), foreground = "#66CCFF", bg = bg_color).grid(row = 0, column = 5)
Logo_text6 = tk.Label(frame1, text = "By Ario", font = ("Calibri body", 12, "bold"), bg = bg_color)
Logo_text6.place(relx = 0.5, rely = 0.5, anchor = "center", y = 25, x = 220, width = 150)
Loading_Bar = Progressbar(frame2, mode="determinate", cursor = "arrow", value = 0)
Loading_Bar.place(relwidth=1, y = -2, x = -1)
Loading_Label = tk.Label(canvas1, font=("Poppins", 10, "bold"), foreground = fg_color, bg = bg_color)
Loading_Label.place(rely = 0.85, relx = 0.5, anchor = "center", x = -40)
Loading_percent = tk.Label(canvas1, text = "", font=("Poppins", 10, "bold"), foreground = fg_color, bg = bg_color)
Loading_percent.place(rely = 0.85, relx = 0.5, anchor = "center", x = 40)

#Menu-Screen
canvas2 = tk.Canvas(win, background = bg_color, highlightthickness=0)
mode_frame = tk.Frame(canvas2, bg = bg_color, width = m1w/3, height = m1h/3)
mode_frame.place(rely = 0.5, relx = 0.5, anchor = "center", y = -30)
mode_l1 = tk.Label(mode_frame, image = m1, width = m1w/3, height = m1h/3, bg=bg_color)
mode_l2 = tk.Label(mode_frame, image = m2, width = m2w/3, height = m2h/3, bg=bg_color)
mode_l2.place(rely = 1.5, relx = 0.5, anchor = "center")
mode_l1.place(rely = 0.5, relx = 0.5, anchor = "center")
m_button = tk.Button(canvas2, bg = bg_color, relief = "sunken", height = 30, width = 60, cursor = "hand2", bd = 0, command = mode_anim, activebackground=bg_color)
m_button.place(relx = 1, x = -75, y = 15)
m_label = tk.Label(canvas2, font=("Poppins", 11, "bold"), fg = fg_color, bg = bg_color)
m_label.place(relx = 1, x = -120, y = 15)
choose_label = tk.Label(canvas2, text = "Choose Game\nMode", font = ("Game Of Squids", 21), fg = fg_color, bg = bg_color)
choose_label.place(rely = 0.5, relx = 0.5, anchor = "center", y = -200, x = 35)
Logo_image = tk.Label(canvas2, bg = bg_color, image = logo1)
Logo_image.place(relx = 0.5, anchor = "center", rely = 0.5, y = -200, x = -160)
c_label = tk.Label(canvas2, text = "Ario Pvt. Ltd. | © 2022-23", font = ("Poppins", 10), foreground = fg_color, bg = bg_color)
c_label.place(relx = 0.5, rely = 0.95, anchor = "center")
btn_frame = tk.Frame(canvas2, bd = 0)
btn_frame.place(relx = 0.5, rely = 0.65, anchor = "center", width = 460, height = 46)
btnAIVP = tk.Label(btn_frame, text = "AI  VS  Player", font = ("Poppins", 11, "bold"), bg = bg_color, relief = "sunken", fg = fg_color, bd = 0)
btnPVP = tk.Label(btn_frame, text = "Player  VS  Player", font = ("Poppins", 11, "bold"), bg = bg_color, relief = "sunken", fg = fg_color, bd = 0)
lt_btn = tk.Button(canvas2, relief = "flat", bd = 0, bg = bg_color, activebackground = bg_color, cursor = "hand2", command = l_click)
lt_btn.place(relx = 0.5, rely = 0.65, anchor = "center", width = 40, height = 40, x = -260)
lt_btn.bind('<Enter>', l_btn_enter)
lt_btn.bind('<Leave>', l_btn_leave)
rt_btn = tk.Button(canvas2, relief = "flat", bd = 0, bg = bg_color, activebackground = bg_color, cursor = "hand2", command = r_click)
rt_btn.place(relx = 0.5, rely = 0.65, anchor = "center", width = 40, height = 40, x = 260)
rt_btn.bind('<Enter>', r_btn_enter)
rt_btn.bind('<Leave>', r_btn_leave)
go_btn = tk.Button(canvas2, image = go_btn_img, bd = 0, relief = "raised", bg = bg_color, activebackground = bg_color, cursor = "hand2", command = play)
go_btn.place(relx = 0.5, rely = 0.77, anchor = "center", width = 115, height = 46)
go_btn.bind('<Enter>', go_btn_enter)
go_btn.bind('<Leave>', go_btn_leave)

#Game-Screen (PVP)
canvas4 = tk.Canvas(win, highlightthickness = 0, bg = bg_color)
outline_label = tk.Label(canvas4, bg = bg_color)
outline_label.place(relx = 0.5, rely = 0.45, anchor = "center", height = 500, width = 500)
back_btn = tk.Button(canvas4, bg = bg_color, relief= "raised", bd = 0, activebackground = bg_color, command = go_back, cursor = "hand2")
back_btn.place(x = 10, y = 10, height = 46, width = 46)
outline1 = tk.Label(canvas4, bg = bg_color)
outline1.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, x = -117, y = -117)
outline2 = tk.Label(canvas4, bg = bg_color)
outline2.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, y = -117)
outline3 = tk.Label(canvas4, bg = bg_color)
outline3.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, x = 117, y = -117)
outline4 = tk.Label(canvas4, bg = bg_color)
outline4.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, x = -117)
outline5 = tk.Label(canvas4, bg = bg_color)
outline5.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109)
outline6 = tk.Label(canvas4, bg = bg_color)
outline6.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, x = 117)
outline7 = tk.Label(canvas4, bg = bg_color)
outline7.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, x = -117, y = 117)
outline8 = tk.Label(canvas4, bg = bg_color)
outline8.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, y = 117)
outline9 = tk.Label(canvas4, bg = bg_color)
outline9.place(relx = 0.5, rely = 0.45, anchor = "center", height = 109, width = 109, x = 117, y = 117)

#Initialization
if MODE == "light_mode":
    m_label.config(text = "Light")
    m_button.config(image = light)
    outline_label.config(image = outline_l)
    back_btn.config(image = back_l)
    btn_frame.config(bg = "#373737")
    Logo_text6.config(fg = "#373737")
    lt_btn.config(image = lt_arrow_b)
    rt_btn.config(image = rt_arrow_b)
    outline1.config(image = outline1_img_l)
    outline2.config(image = outline2_img_l)
    outline3.config(image = outline3_img_l)
    outline4.config(image = outline4_img_l)
    outline5.config(image = outline5_img_l)
    outline6.config(image = outline6_img_l)
    outline7.config(image = outline7_img_l)
    outline8.config(image = outline8_img_l)
    outline9.config(image = outline9_img_l)
elif MODE == "dark_mode":
    m_label.config(text = "Dark")
    m_button.config(image = dark)
    outline_label.config(image = outline_d)
    back_btn.config(image = back_d)
    btn_frame.config(bg = "#D6D6D6")
    Logo_text6.config(fg = "#D6D6D6")
    lt_btn.config(image = lt_arrow_w)
    rt_btn.config(image = rt_arrow_w)
    outline1.config(image = outline1_img_d)
    outline2.config(image = outline2_img_d)
    outline3.config(image = outline3_img_d)
    outline4.config(image = outline4_img_d)
    outline5.config(image = outline5_img_d)
    outline6.config(image = outline6_img_d)
    outline7.config(image = outline7_img_d)
    outline8.config(image = outline8_img_d)
    outline9.config(image = outline9_img_d)

print("--[App Launched]--")
win.mainloop()

'''
Ideas:
-Menu bar at game screen for in-game controls like music, sfx and help
-Floating Animations for widgets on game screen
-Game of Chance 
'''

