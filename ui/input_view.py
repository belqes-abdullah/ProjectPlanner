import customtkinter as ctk
from ui.theme import COLORS, FONTS

DEFAULT_TASKS = [
    ("التصميم", 3, 5, 10),
    ("التطوير", 8, 12, 22),
    ("الاختبار", 4, 7, 14),
    ("التسليم", 1, 2, 5),
]


class InputView(ctk.CTkFrame):
    def __init__(self, master, on_back, on_run):
        super().__init__(master, fg_color=COLORS["bg_main"], corner_radius=0)
        self.on_back = on_back
        self.on_run = on_run
        self.task_rows = []  

        header_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_main"], corner_radius=0)
        header_frame.pack(fill="x", padx=50, pady=(28, 10))

        back_btn = ctk.CTkButton(
            header_frame,
            text="→  رجوع للرئيسية",
            font=FONTS["badge"],
            fg_color="transparent",
            hover_color="#EBF3F5",
            text_color=COLORS["primary"],
            border_width=1,
            border_color=COLORS["border"],
            width=140,
            height=38,
            corner_radius=8,
            command=self.on_back,
        )
        back_btn.pack(side="left")

        title_lbl = ctk.CTkLabel(
            header_frame,
            text="إدخال بيانات المشروع",
            font=("Segoe UI", 28, "bold"),
            text_color=COLORS["primary"],
        )
        title_lbl.pack(side="right")

        subtitle_lbl = ctk.CTkLabel(
            self,
            text="حدّد موعد التسليم النهائي، وعدّل مهام مشروعك أو أضف مهام جديدة قبل بدء المحاكاة.",
            font=FONTS["body"],
            text_color=COLORS["text_muted"],
            anchor="e",
        )
        subtitle_lbl.pack(fill="x", padx=50, pady=(0, 18))

        settings_card = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_card"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        settings_card.pack(fill="x", padx=50, pady=(0, 16))

        settings_inner = ctk.CTkFrame(settings_card, fg_color="transparent")
        settings_inner.pack(pady=16, padx=24, anchor="e")

        # عدد المحاكاة
        self.sims_entry = ctk.CTkEntry(
            settings_inner,
            width=140,
            height=38,
            justify="center",
            font=("Segoe UI", 14),
            border_color=COLORS["secondary"],
        )
        self.sims_entry.insert(0, "1000000")
        self.sims_entry.pack(side="left", padx=(0, 10))

        ctk.CTkLabel(
            settings_inner,
            text="عدد المحاكاة",
            font=("Segoe UI", 15, "bold"),
            text_color=COLORS["primary"],
        ).pack(side="left", padx=(0, 35))

        # الموعد النهائي المستهدف
        self.target_entry = ctk.CTkEntry(
            settings_inner,
            width=100,
            height=38,
            justify="center",
            font=("Segoe UI", 14),
            border_color=COLORS["secondary"],
        )
        self.target_entry.insert(0, "30")
        self.target_entry.pack(side="left", padx=(0, 10))

        ctk.CTkLabel(
            settings_inner,
            text="الموعد المستهدف (أيام)",
            font=("Segoe UI", 15, "bold"),
            text_color=COLORS["primary"],
        ).pack(side="left")

        tasks_card = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_card"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        tasks_card.pack(fill="both", expand=True, padx=50, pady=(0, 14))

        headers_frame = ctk.CTkFrame(tasks_card, fg_color="transparent")
        headers_frame.pack(fill="x", padx=20, pady=(14, 6))
        headers_frame.grid_columnconfigure(0, weight=0, minsize=50)   # حذف
        headers_frame.grid_columnconfigure(1, weight=1)               # أسوأ مدة
        headers_frame.grid_columnconfigure(2, weight=1)               # المدة المتوقعة
        headers_frame.grid_columnconfigure(3, weight=1)               # أقل مدة
        headers_frame.grid_columnconfigure(4, weight=2)               # اسم المهمة

        col_titles = [
            (0, "حذف"),
            (1, "أسوأ مدة (أيام)"),
            (2, "المدة المتوقعة (أيام)"),
            (3, "أقل مدة (أيام)"),
            (4, "اسم المهمة"),
        ]
        for col, text in col_titles:
            ctk.CTkLabel(
                headers_frame,
                text=text,
                font=("Segoe UI", 13, "bold"),
                text_color=COLORS["secondary"],
            ).grid(row=0, column=col, padx=8)

        self.rows_container = ctk.CTkScrollableFrame(
            tasks_card,
            fg_color="transparent",
            corner_radius=0,
        )
        self.rows_container.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        self.rows_container.grid_columnconfigure(0, weight=0, minsize=50)
        self.rows_container.grid_columnconfigure(1, weight=1)
        self.rows_container.grid_columnconfigure(2, weight=1)
        self.rows_container.grid_columnconfigure(3, weight=1)
        self.rows_container.grid_columnconfigure(4, weight=2)

        for name, low, mode, high in DEFAULT_TASKS:
            self.add_task_row(name, low, mode, high)

        add_btn = ctk.CTkButton(
            tasks_card,
            text="+ إضافة مهمة جديدة",
            font=("Segoe UI", 14, "bold"),
            fg_color="#EBF3F5",
            hover_color="#D8E7EC",
            text_color=COLORS["primary"],
            height=40,
            corner_radius=8,
            command=lambda: self.add_task_row("", "", "", ""),
        )
        add_btn.pack(pady=(0, 14))

        bottom_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_main"], corner_radius=0)
        bottom_frame.pack(fill="x", padx=50, pady=(4, 26))

        self.error_lbl = ctk.CTkLabel(
            bottom_frame,
            text="",
            font=("Segoe UI", 13, "bold"),
            text_color="#D9534F",
        )
        self.error_lbl.pack(side="right", padx=(16, 0))

        self.run_btn = ctk.CTkButton(
            bottom_frame,
            text="تشغيل التحليل المتوازي  ←",
            font=FONTS["button"],
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            text_color="#FFFFFF",
            width=260,
            height=50,
            corner_radius=12,
            command=self.handle_run,
        )
        self.run_btn.pack(side="left")

    def add_task_row(self, name="", low="", mode="", high=""):
        row_frame = ctk.CTkFrame(self.rows_container, fg_color="#FFFFFF", corner_radius=8)
        row_frame.pack(fill="x", pady=5, padx=4)
        row_frame.grid_columnconfigure(0, weight=0, minsize=50)
        row_frame.grid_columnconfigure(1, weight=1)
        row_frame.grid_columnconfigure(2, weight=1)
        row_frame.grid_columnconfigure(3, weight=1)
        row_frame.grid_columnconfigure(4, weight=2)

        del_btn = ctk.CTkButton(
            row_frame,
            text="✕",
            width=34,
            height=34,
            fg_color="transparent",
            hover_color="#FDECEC",
            text_color="#D9534F",
            font=("Segoe UI", 14, "bold"),
            corner_radius=6,
            command=lambda rf=row_frame: self.remove_task_row(rf),
        )
        del_btn.grid(row=0, column=0, padx=8, pady=8)

        high_e = ctk.CTkEntry(row_frame, justify="center", height=36, border_color=COLORS["border"])
        high_e.insert(0, str(high))
        high_e.grid(row=0, column=1, padx=8, pady=8, sticky="ew")

        mode_e = ctk.CTkEntry(row_frame, justify="center", height=36, border_color=COLORS["border"])
        mode_e.insert(0, str(mode))
        mode_e.grid(row=0, column=2, padx=8, pady=8, sticky="ew")

        low_e = ctk.CTkEntry(row_frame, justify="center", height=36, border_color=COLORS["border"])
        low_e.insert(0, str(low))
        low_e.grid(row=0, column=3, padx=8, pady=8, sticky="ew")

        name_e = ctk.CTkEntry(row_frame, justify="right", height=36, border_color=COLORS["border"], placeholder_text="اسم المهمة...")
        name_e.insert(0, str(name))
        name_e.grid(row=0, column=4, padx=10, pady=8, sticky="ew")

        self.task_rows.append((row_frame, name_e, low_e, mode_e, high_e))

    def remove_task_row(self, row_frame):
        if len(self.task_rows) <= 1:
            self.error_lbl.configure(text="يجب أن يبقى هناك مهمة واحدة على الأقل.")
            return

        self.error_lbl.configure(text="")
        self.task_rows = [r for r in self.task_rows if r[0] != row_frame]
        row_frame.destroy()

    def handle_run(self):
        self.error_lbl.configure(text="")
        try:
            target_days = float(self.target_entry.get().strip())
            if target_days <= 0:
                raise ValueError("الموعد المستهدف يجب أن يكون أكبر من صفر.")

            total_sims = int(self.sims_entry.get().strip().replace(",", ""))
            if total_sims < 1000:
                raise ValueError("يفضّل أن يكون عدد المحاكاة 1,000 على الأقل.")

            tasks = []
            for idx, (_, name_e, low_e, mode_e, high_e) in enumerate(self.task_rows, start=1):
                name = name_e.get().strip() or f"مهمة {idx}"
                low = float(low_e.get().strip())
                mode = float(mode_e.get().strip())
                high = float(high_e.get().strip())
                if not (0 <= low <= mode <= high):
                    raise ValueError(f"تأكد من ترتيب الأيام في «{name}»: أقل ≤ متوقعة ≤ أسوأ.")
                tasks.append((low, mode, high))

            if not tasks:
                raise ValueError("أضف مهمة واحدة على الأقل.")

        except ValueError as e:
            self.error_lbl.configure(text=f"خطأ في الإدخال: {e}")
            return

        self.on_run(target_days, total_sims, tasks)