import tkinter as tk
from tkinter import ttk
from Itemsystem import Itemsystem

class ItemGUI(Itemsystem):   
    def __init__(self):
        new_array1=["商品1","商品2","商品3"]
        super().__init__()   # ← DB 初期化を継承
        self.new_roof=tk.Tk()
        self.new_roof.title("new")
        self.new_roof.geometry("400x400+400+150")
        self.new_roof.resizable(False, False)


        self.new_ravel1=tk.Label(text="")
        self.new_ravel1.grid(row=0,column=0)

        self.new_ravel2=tk.Label(text="商品名")
        self.new_ravel2.grid(row=0,column=1)

        self.new_ravel3=tk.Label(text="種類")
        self.new_ravel3.grid(row=0,column=2)

        self.new_ravel4=tk.Label(text="値段")
        self.new_ravel4.grid(row=0,column=3)

        self.new_ravel5=tk.Label(text="個数")
        self.new_ravel5.grid(row=0,column=4)

        self.new_text=tk.Entry(self.new_roof)
        self.new_text.grid(row=1,column=1)

        self.new_choice=ttk.Combobox(self.new_roof,values=new_array1,state="readonly",width=6)
        self.new_choice.grid(row=1,column=2)

        self.new_mene=tk.Entry(self.new_roof,width=7)
        self.new_mene.grid(row=1,column=3)

        self.new_score=tk.Spinbox(self.new_roof,from_=0,to=99,increment=1,width=3,font=("Arial",12))
        self.new_score.grid(row=1,column=4)
        self.new_score.delete(0, tk.END)

        self.update_ravel1=tk.Label(text="商品番号")
        self.update_ravel1.grid(row=4,column=0)

        self.update_ravel2=tk.Label(text="商品名")
        self.update_ravel2.grid(row=4,column=1)

        self.update_ravel3=tk.Label(text="種類")
        self.update_ravel3.grid(row=4,column=2)

        self.update_ravel4=tk.Label(text="値段")
        self.update_ravel4.grid(row=4,column=3)

        self.update_ravel5=tk.Label(text="個数")
        self.update_ravel5.grid(row=4,column=4)

        self.update_id=tk.Entry(self.new_roof, width=4)
        self.update_id.grid(row=5,column=0)

        self.update_text=tk.Entry(self.new_roof)
        self.update_text.grid(row=5,column=1)

        self.update_choice=ttk.Combobox(self.new_roof,values=new_array1,state="readonly",width=6)
        self.update_choice.grid(row=5,column=2)

        self.update_mene=tk.Entry(self.new_roof,width=7)
        self.update_mene.grid(row=5,column=3)

        self.update_score=tk.Spinbox(self.new_roof,from_=0,to=99,increment=1,width=3,font=("Arial",12))
        self.update_score.grid(row=5,column=4)
        self.update_score.delete(0, tk.END)

        self.update_ravel4=tk.Label(text="削除番号")
        self.update_ravel4.grid(row=2,column=3)

        self.update_ravel4=tk.Label(text="上書番号")
        self.update_ravel4.grid(row=3,column=3)

        #ID呼び出し
        self.ID_list = self.Select_Item()

        self.delete_na=ttk.Combobox(self.new_roof,width=3, state="readonly")
        self.delete_na.grid(row=2,column=4)
        self.delete_na["values"] = self.ID_list

        self.update_na=ttk.Combobox(self.new_roof,width=3, state="readonly")
        self.update_na.grid(row=3,column=4)
        self.update_na["values"] = self.ID_list

        self.new_bottom1=tk.Button(self.new_roof,text="登録",command= self.Save_record)
        self.new_bottom1.grid(row=1,column=5)

        self.new_bottom2=tk.Button(self.new_roof,text="削除",command=self.Delete_record)
        self.new_bottom2.grid(row=2,column=5)

        self.new_bottom3=tk.Button(self.new_roof,text="読込",command=self.Load_record)
        self.new_bottom3.grid(row=3,column=5)

        self.new_bottom4=tk.Button(self.new_roof,text="上書",command=self.update_record)
        self.new_bottom4.grid(row=5,column=5)

        self.tree=ttk.Treeview(self.new_roof,columns=("ID", "名前", "種類", "値段", "個数"),
                        show="headings",
                        height=10)
        self.tree.grid(row=6, column=0, columnspan=6, pady=10)

        self.scroll_y = ttk.Scrollbar(self.new_roof, orient="vertical", command=self.tree.yview)
        self.scroll_y.grid(row=6, column=5, sticky="ns")

        self.tree.configure(yscrollcommand=self.scroll_y.set)

        # 見出し
        self.tree.heading("ID", text="ID")
        self.tree.heading("名前", text="名前")
        self.tree.heading("種類", text="種類")
        self.tree.heading("値段", text="値段")
        self.tree.heading("個数", text="個数")

        # 列幅
        self.tree.column("ID", width=40)
        self.tree.column("名前", width=80)
        self.tree.column("種類", width=60)
        self.tree.column("値段", width=60)
        self.tree.column("個数", width=60)

        self.Display_record ()

        self.new_roof.mainloop()
        self.conne.close()