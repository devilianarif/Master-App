"""Optional local Tk UI for the existing backup engine. No upload or shell."""
import threading
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import queue
import backup_local as engine

def main():
    root = tk.Tk()
    root.title("Master Backup Center — Local")
    root.geometry("620x400")
    mode = tk.StringVar(value="backup")
    kind = tk.StringVar(value="application")
    project = tk.StringVar(value="")
    source = tk.StringVar(value="")
    dest = tk.StringVar(value="")
    status = tk.StringVar(value="Ready. No Git upload.")
    events = queue.Queue()
    panel = ttk.Frame(root, padding=16); panel.pack(fill="both", expand=True)
    for label, var, values in [("Operation",mode,("backup","verify","restore")),("Category",kind,tuple(sorted(engine.KINDS)))]:
        ttk.Label(panel,text=label).pack(anchor="w")
        ttk.Combobox(panel,textvariable=var,values=values,state="readonly").pack(fill="x")
    ttk.Label(panel,text="Project ID (backup only)").pack(anchor="w")
    ttk.Entry(panel,textvariable=project).pack(fill="x")
    def choose_source():
        selected = filedialog.askdirectory() if mode.get()=="backup" else filedialog.askopenfilename(filetypes=[("ZIP archive","*.zip")])
        if selected: source.set(selected)
    def choose_dest():
        selected = filedialog.askdirectory()
        if selected: dest.set(selected)
    for label,var,choose in [("Source folder / ZIP",source,choose_source),("Restore target (new folder; type full path)",dest,choose_dest)]:
        ttk.Label(panel,text=label).pack(anchor="w")
        row=ttk.Frame(panel);row.pack(fill="x")
        ttk.Entry(row,textvariable=var).pack(side="left",fill="x",expand=True)
        ttk.Button(row,text="Browse",command=choose).pack(side="right")
    def run():
        operation, cat, ident, src, target = mode.get(),kind.get(),project.get(),source.get(),dest.get()
        if not src or (operation=="backup" and not ident) or (operation=="restore" and not target):
            messagebox.showerror("Missing input","Select the required paths and project ID.")
            return
        if operation!="verify" and not messagebox.askokcancel("Confirm local operation","Confirm selected paths. Backup replaces latest.zip only after verification; restore needs a new folder. No upload."):
            return
        button.configure(state="disabled"); status.set("Running…")
        def worker():
            try:
                if operation=="backup": result=engine.backup(Path(src),Path(__file__).resolve().parent/"local",cat,ident)
                elif operation=="verify": result=engine.verify(Path(src))
                else: result=engine.restore(Path(src),Path(target))
                events.put(("Verified",str(result)))
            except Exception as exc:
                events.put(("Failed",type(exc).__name__+": "+str(exc)))
        threading.Thread(target=worker,daemon=False).start()
    def poll():
        try:
            title, detail=events.get_nowait()
            status.set(title);button.configure(state="normal")
            if title=="Failed":messagebox.showerror(title,detail)
            else:messagebox.showinfo(title,detail)
        except queue.Empty: pass
        root.after(150,poll)
    def close():
        if str(button.cget("state"))=="disabled":
            messagebox.showwarning("Busy","Wait for local operation to finish before closing.")
        else:root.destroy()
    button=ttk.Button(panel,text="Run local operation",command=run);button.pack(fill="x",pady=12)
    ttk.Label(panel,textvariable=status).pack(anchor="w")
    root.protocol("WM_DELETE_WINDOW",close);root.after(150,poll);root.mainloop()

if __name__=="__main__":main()
