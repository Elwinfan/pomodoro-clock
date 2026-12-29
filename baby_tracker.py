"""新生儿护理记录软件 - 记录吃奶、睡眠、排便"""
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime
import json
import os


class BabyTracker:
    def __init__(self, root):
        self.root = root
        self.root.title("👶 新生儿护理记录")
        self.root.geometry("700x550")
        self.root.resizable(False, False)

        self.data_file = "baby_records.json"
        self.records = self.load_records()

        self.setup_ui()
        self.refresh_history()

    def load_records(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []

    def save_records(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.records, f, ensure_ascii=False, indent=2)

    def setup_ui(self):
        # 标题
        title = tk.Label(
            self.root,
            text="👶 新生儿护理记录",
            font=("Microsoft YaHei", 18, "bold"),
            fg="#5dade2"
        )
        title.pack(pady=15)

        # 记录类型选择
        type_frame = tk.Frame(self.root)
        type_frame.pack(pady=10)

        tk.Label(type_frame, text="记录类型：", font=("Microsoft YaHei", 11)).pack(side=tk.LEFT, padx=5)

        self.record_type = tk.StringVar(value="feeding")
        types = [("🍼 吃奶", "feeding"), ("😴 睡眠", "sleeping"), ("💩 排便", "diaper")]

        for text, value in types:
            rb = tk.Radiobutton(
                type_frame,
                text=text,
                variable=self.record_type,
                value=value,
                command=self.update_form,
                font=("Microsoft YaHei", 11)
            )
            rb.pack(side=tk.LEFT, padx=10)

        # 动态表单区域
        self.form_frame = tk.Frame(self.root)
        self.form_frame.pack(pady=15)

        # 按钮
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(
            btn_frame,
            text="💾 保存记录",
            command=self.save_record,
            font=("Microsoft YaHei", 12),
            width=15,
            bg="#58d68d",
            fg="white",
            relief="flat"
        ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            btn_frame,
            text="🗑️ 清空记录",
            command=self.clear_all_records,
            font=("Microsoft YaHei", 12),
            width=15,
            bg="#e74c3c",
            fg="white",
            relief="flat"
        ).pack(side=tk.LEFT, padx=5)

        # 历史记录
        history_frame = tk.Frame(self.root)
        history_frame.pack(pady=10, fill=tk.BOTH, expand=True, padx=20)

        tk.Label(
            history_frame,
            text="📋 最近记录",
            font=("Microsoft YaHei", 12, "bold")
        ).pack(anchor=tk.W)

        self.history_text = scrolledtext.ScrolledText(
            history_frame,
            height=12,
            font=("Consolas", 10),
            wrap=tk.WORD
        )
        self.history_text.pack(fill=tk.BOTH, expand=True, pady=5)

        self.update_form()

    def update_form(self):
        # 清空表单
        for widget in self.form_frame.winfo_children():
            widget.destroy()

        record_type = self.record_type.get()

        if record_type == "feeding":
            self.create_feeding_form()
        elif record_type == "sleeping":
            self.create_sleeping_form()
        elif record_type == "diaper":
            self.create_diaper_form()

    def create_feeding_form(self):
        tk.Label(self.form_frame, text="类型：", font=("Microsoft YaHei", 10)).grid(row=0, column=0, padx=5, pady=5)
        self.feeding_type = tk.StringVar(value="母乳")
        ttk.Combobox(self.form_frame, textvariable=self.feeding_type, values=["母乳", "配方奶", "混合"], width=10, state="readonly").grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.form_frame, text="量(ml)：", font=("Microsoft YaHei", 10)).grid(row=0, column=2, padx=5, pady=5)
        self.amount = tk.StringVar(value="")
        tk.Entry(self.form_frame, textvariable=self.amount, width=10).grid(row=0, column=3, padx=5, pady=5)

        tk.Label(self.form_frame, text="备注：", font=("Microsoft YaHei", 10)).grid(row=0, column=4, padx=5, pady=5)
        self.note = tk.StringVar(value="")
        tk.Entry(self.form_frame, textvariable=self.note, width=20).grid(row=0, column=5, padx=5, pady=5)

    def create_sleeping_form(self):
        tk.Label(self.form_frame, text="状态：", font=("Microsoft YaHei", 10)).grid(row=0, column=0, padx=5, pady=5)
        self.sleep_status = tk.StringVar(value="入睡")
        ttk.Combobox(self.form_frame, textvariable=self.sleep_status, values=["入睡", "醒来"], width=10, state="readonly").grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.form_frame, text="备注：", font=("Microsoft YaHei", 10)).grid(row=0, column=2, padx=5, pady=5)
        self.note = tk.StringVar(value="")
        tk.Entry(self.form_frame, textvariable=self.note, width=30).grid(row=0, column=3, columnspan=2, padx=5, pady=5)

    def create_diaper_form(self):
        tk.Label(self.form_frame, text="类型：", font=("Microsoft YaHei", 10)).grid(row=0, column=0, padx=5, pady=5)
        self.diaper_type = tk.StringVar(value="便便")
        ttk.Combobox(self.form_frame, textvariable=self.diaper_type, values=["便便", "尿尿", "混合"], width=10, state="readonly").grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.form_frame, text="备注：", font=("Microsoft YaHei", 10)).grid(row=0, column=2, padx=5, pady=5)
        self.note = tk.StringVar(value="")
        tk.Entry(self.form_frame, textvariable=self.note, width=30).grid(row=0, column=3, columnspan=2, padx=5, pady=5)

    def save_record(self):
        now = datetime.now()
        timestamp = now.strftime("%Y-%m-%d %H:%M:%S")

        record = {
            "time": timestamp,
            "type": self.record_type.get(),
            "note": self.note.get()
        }

        record_type = self.record_type.get()

        if record_type == "feeding":
            record["feeding_type"] = self.feeding_type.get()
            record["amount"] = self.amount.get()
        elif record_type == "sleeping":
            record["sleep_status"] = self.sleep_status.get()
        elif record_type == "diaper":
            record["diaper_type"] = self.diaper_type.get()

        self.records.insert(0, record)
        self.save_records()
        self.refresh_history()

        # 清空输入
        self.note.set("")
        if hasattr(self, 'amount'):
            self.amount.set("")

        messagebox.showinfo("成功", "记录已保存！")

    def refresh_history(self):
        self.history_text.delete(1.0, tk.END)

        if not self.records:
            self.history_text.insert(tk.END, "暂无记录")
            return

        for i, record in enumerate(self.records[:50]):  # 显示最近50条
            timestamp = record["time"]
            note = record.get("note", "")

            if record["type"] == "feeding":
                icon = "🍼"
                details = f"{record.get('feeding_type', '')}"
                if record.get("amount"):
                    details += f" {record['amount']}ml"
            elif record["type"] == "sleeping":
                icon = "😴"
                details = f"{record.get('sleep_status', '')}"
            elif record["type"] == "diaper":
                icon = "💩"
                details = f"{record.get('diaper_type', '')}"
            else:
                icon = "📝"
                details = ""

            line = f"{timestamp} {icon} {details}"
            if note:
                line += f" - {note}"
            line += "\n"

            self.history_text.insert(tk.END, line)

    def clear_all_records(self):
        if messagebox.askyesno("确认", "确定要清空所有记录吗？此操作不可恢复！"):
            self.records = []
            self.save_records()
            self.refresh_history()
            messagebox.showinfo("成功", "所有记录已清空！")


def main():
    root = tk.Tk()
    app = BabyTracker(root)
    root.mainloop()


if __name__ == "__main__":
    main()
