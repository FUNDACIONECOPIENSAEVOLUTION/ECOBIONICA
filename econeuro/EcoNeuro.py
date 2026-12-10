import tkinter as tk
from tkinter import ttk
import numpy as np
from brainflow.board_shim import BoardShim, BrainFlowInputParams, BoardIds

root = tk.Tk()
root.title("EcoNeuro BCI Studio - v0.1")
root.geometry("1050x720")
root.configure(bg="#101820")
board = BoardShim(BoardIds.SYNTHETIC_BOARD.value, BrainFlowInputParams())
running = False
timer = None
tk.Label(root, text="ECONEURO BCI STUDIO", font=("Segoe UI",22,"bold"), bg="#101820", fg="#55e6a5").pack(pady=8)
tk.Label(root,text="Fundacion Ecopiensa Evolution | EEG SIMULADO",bg="#101820",fg="white").pack()
status = tk.StringVar(value="Sistema detenido")
canvas = tk.Canvas(root,bg="#091118",highlightthickness=0)
canvas.pack(fill="both",expand=True,padx=15,pady=10)

def update():
    global timer
    if not running:
        return
    data = board.get_current_board_data(500)
    canvas.delete("all")
    width,height = canvas.winfo_width(),canvas.winfo_height()
    channels = BoardShim.get_eeg_channels(BoardIds.SYNTHETIC_BOARD.value)
    row = height / len(channels)
    for i,ch in enumerate(channels):
        y = row*(i+0.5)
        canvas.create_text(30,y,text=f"EEG {i+1:02}",fill="#a8bfc9")
        canvas.create_line(65,y,width,y,fill="#20313c")
        if data.shape[1]>1:
            signal=data[ch]-np.mean(data[ch])
            scale=max(np.max(np.abs(signal)),1)
            points=[]
            for j,value in enumerate(signal):
                points.extend([65+j*(width-70)/(len(signal)-1),y-value/scale*row*0.40])
            canvas.create_line(*points,fill="#55e6a5",width=1)
    timer=root.after(100,update)

def stop():
    global running,timer
    running=False
    if timer is not None:
        root.after_cancel(timer)
        timer=None
    if board.is_prepared():
        board.release_session()
    status.set("Sistema detenido - Recursos liberados")

def start():
    global running
    if running:
        return
    try:
        board.prepare_session()
        board.start_stream()
        running=True
        status.set("SIMULACION ACTIVA | 16 EEG | 250 Hz")
        update()
    except Exception as e:
        stop()
        status.set(str(e))

def close():
    stop()
    root.destroy()

controls=ttk.Frame(root)
controls.pack(pady=5)
for label,action in [("Iniciar simulacion",start),("Detener",stop),("Salir",close)]:
    ttk.Button(controls,text=label,command=action).pack(side="left",padx=8)
tk.Label(root,textvariable=status,bg="#101820",fg="#55e6a5").pack(pady=10)
root.protocol("WM_DELETE_WINDOW",close)
root.mainloop()
