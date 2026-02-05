import tkinter as tk
import sqlite3
import os
from tkinter import messagebox
#名前＝Name　種類＝Type　値段＝Price　個数＝Quantity　選択＝Select
#元ID＝Old_ID　新ID＝New_ID

class Itemsystem:
    def __init__ (self):
        self.base_dir = os.path.dirname(__file__)
        self.db_path = os.path.join(self.base_dir, "データーベース.db")
        try:
            if not os.path.exists(self.db_path):
                raise FileNotFoundError("データベースがありません")
            self.conne = sqlite3.connect(self.db_path)
            self.cursor=self.conne.cursor()
            
        except FileNotFoundError:
            messagebox.showerror("エラー","データベースがありません")
            exit()
        except sqlite3.Error as e:
            messagebox.showerror("エラー","データが壊れています")
            exit()
            

    #再表示
    def ReLoad_record(self):
        self.cursor.execute("SELECT ID FROM NewTable")
        rows = self.cursor.fetchall()
        name_list = [row[0] for row in rows]
        self.delete_na["values"] = name_list
        self.delete_na.set("")
        self.update_na["values"] = name_list
        self.update_na.set("")
    #登録
    def Save_record(self):
        Name=self.new_text.get()
        Type=self.new_choice.get()
    
        Price_text=self.new_mene.get()
        if Price_text.strip() == "":
            Price = 0
        else:
            if not Price_text.isdigit():
                messagebox.showerror("入力エラー","数字で入力してください")
                return
            Price = int(Price_text)

        Quantity_text=self.new_score.get()
        if Quantity_text.strip() == "":
            Quantity = 0
        else:
            if not Quantity_text.isdigit():
                messagebox.showerror("入力エラー","数字で入力してください")
                return
            Quantity = int(Quantity_text)

        self.cursor.execute(
        "INSERT INTO NewTable(名前,種類,値段,個数)VALUES(?,?,?,?)",
        (Name,Type,Price,Quantity)
        )
        self.conne.commit()

        self.ReLoad_record()
        self.Display_record ()

        self.new_text.delete(0, tk.END)
        self.new_choice.set("")
        self.new_mene.delete(0, tk.END)
        self.new_score.delete(0, tk.END)
    #削除
    def Delete_record(self):
        if not self.delete_na.get():
            messagebox.showerror("選択エラー","削除する番号を選んでください")
            return

        SelectID=self.delete_na.get()
        if SelectID:
            self.cursor.execute("DELETE FROM NewTable WHERE ID=?", (int(SelectID),))
        self.conne.commit()
    
        self.ReLoad_record()
        self.Display_record()
    #読込
    def Load_record(self):
        if not self.update_na.get():
            messagebox.showerror("選択エラー","検索する番号を選んでください")
            return
    
        SelectID=self.update_na.get()
        if not SelectID:
            return
        if SelectID:
            self.cursor.execute("SELECT 名前,種類,値段,個数 FROM NewTable WHERE ID=?", (int(SelectID),))
            row=self.cursor.fetchone()
        if row is None:
                messagebox.showerror("エラー", "データが見つかりません")
                return

        self.update_id.delete(0,tk.END)
        self.update_id.insert(0,SelectID)
        
        self.update_text.delete(0,tk.END)
        self.update_text.insert(0,row[0])

        self.update_choice.set(row[1])
        
        self.update_mene.delete(0,tk.END)
        self.update_mene.insert(0,row[2])

        self.update_score.delete(0,tk.END)
        self.update_score.insert(0,row[3])   
    #上書き
    def update_record(self):
        if not self.update_na.get():
            messagebox.showerror("選択エラー","検索する番号を選んでください")
            return
        
        Old_ID = int(self.update_na.get() ) 
        New_ID_text = self.update_id.get().strip()   
        if New_ID_text == "":
            messagebox.showerror("入力エラー", "IDを入力してください")
            return
        
        if not New_ID_text.isdigit():
            messagebox.showerror("入力エラー","数字で入力してください")
            return
        New_ID = int(New_ID_text) 

        Name = self.update_text.get()
        Type = self.update_choice.get()
        Price_text = self.update_mene.get().strip()
        if Price_text == "":
            Price = 0
        else:
            if not Price_text.isdigit():
                messagebox.showerror("入力エラー","数字で入力してください")
                return
            Price = int(Price_text)
        Quantity_text = self.update_score.get().strip()
        if Quantity_text == "":
            Quantity = 0
        else:
            if not Quantity_text.isdigit():
                messagebox.showerror("入力エラー","数字で入力してください")
                return
            Quantity = int(Quantity_text)
        if not Old_ID:
            return 
        if New_ID==0:
            messagebox.showerror("入力エラー","0は入力できません")
            return
        self.cursor.execute("SELECT count(*) from NewTable  where ID=?",(int(New_ID),))
        count=self.cursor.fetchone()[0]

        if count> 0 and New_ID!=Old_ID:
            messagebox.showerror("重複エラー","重複しています")
            return          

        self.cursor.execute(
        "update NewTable set ID=?,名前=?,種類=?,値段=?,個数=? where ID=?",
        (New_ID, Name, Type, Price, Quantity, Old_ID)
        )
        self.conne.commit()
        
        self.ReLoad_record()
        self.Display_record ()
    #表表示
    def Display_record (self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        self.cursor.execute("SELECT ID, 名前, 種類, 値段, 個数 FROM NewTable")
        rows=self.cursor.fetchall()

        for r in rows:
            self.tree.insert("",tk.END,values=r)

    def Select_Item(self):
        self.cursor.execute("SELECT ID FROM NewTable")
        rows = self.cursor.fetchall()
        name_list = [row[0] for row in rows]
        return name_list