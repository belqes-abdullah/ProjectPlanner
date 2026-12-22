import threading
import customtkinter as ctk
from ui.theme import COLORS, FONTS
from core.simulation import run_parallel_benchmark


class ResultsView(ctk.CTkFrame):
    def __init__(self, master, target_days, total_sims, tasks, on_edit, on_home):
        super().__init__(master, fg_color=COLORS["bg_main"], corner_radius=0)
        self.target_days = target_days
        self.total_sims = total_sims
        self.tasks = tasks
        self.on_edit = on_edit
        self.on_home = on_home

        header_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_main"], corner_radius=0)
        header_frame.pack(fill="x", padx=50, pady=(16, 4))

        home_btn = ctk.CTkButton(
            header_frame,
            text="الصفحة الرئيسية",
            font=FONTS["badge"],
            fg_color="transparent",
            hover_color="#EBF3F5",
            text_color=COLORS["primary"],
            border_width=1,
            border_color=COLORS["border"],
            width=140,
            height=36,
            corner_radius=8,
            command=self.on_home,
        )
        home_btn.pack(side="left")

        title_lbl = ctk.CTkLabel(
            header_frame,
            text="نتائج التحليل والأداء",
            font=("Segoe UI", 26, "bold"),
            text_color=COLORS["primary"],
        )
        title_lbl.pack(side="right")

        self.status_lbl = ctk.CTkLabel(
            self,
            text="جاري تنفيذ المحاكاة المتوازية",
            font=("Segoe UI", 14),
            text_color=COLORS["secondary"],
            anchor="e",
        )
        self.status_lbl.pack(fill="x", padx=50, pady=(0, 10))

        self.summary_card = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_card"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        self.summary_card.pack(fill="x", padx=50, pady=(0, 12))

        self.prob_val_lbl = ctk.CTkLabel(
            self.summary_card,
            text="—%",
            font=("Segoe UI", 32, "bold"),
            text_color=COLORS["primary"],
        )
        self.prob_val_lbl.pack(pady=(12, 0))

        self.prob_title_lbl = ctk.CTkLabel(
            self.summary_card,
            text="احتمال إنجاز المشروع في الموعد المحدد",
            font=("Segoe UI", 15),
            text_color=COLORS["text_muted"],
        )
        self.prob_title_lbl.pack(pady=(0, 10))

        metrics_row = ctk.CTkFrame(self.summary_card, fg_color="transparent")
        metrics_row.pack(fill="x", padx=40, pady=(0, 10))
        for col in range(4):
            metrics_row.grid_columnconfigure(col, weight=1)

        max_box = ctk.CTkFrame(
            metrics_row,
            fg_color="#FFFFFF",
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=10,
        )
        max_box.grid(row=0, column=0, padx=8, sticky="ew")

        ctk.CTkLabel(
            max_box,
            text="أطول مدة (أيام)",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["secondary"],
        ).pack(pady=(8, 0))

        self.max_val_lbl = ctk.CTkLabel(
            max_box,
            text="—",
            font=("Segoe UI", 20, "bold"),
            text_color=COLORS["primary"],
        )
        self.max_val_lbl.pack(pady=(0, 8))

        min_box = ctk.CTkFrame(
            metrics_row,
            fg_color="#FFFFFF",
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=10,
        )
        min_box.grid(row=0, column=1, padx=8, sticky="ew")

        ctk.CTkLabel(
            min_box,
            text="أقصر مدة (أيام)",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["secondary"],
        ).pack(pady=(8, 0))

        self.min_val_lbl = ctk.CTkLabel(
            min_box,
            text="—",
            font=("Segoe UI", 20, "bold"),
            text_color=COLORS["primary"],
        )
        self.min_val_lbl.pack(pady=(0, 8))

        avg_box = ctk.CTkFrame(
            metrics_row,
            fg_color="#FFFFFF",
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=10,
        )
        avg_box.grid(row=0, column=2, padx=8, sticky="ew")

        ctk.CTkLabel(
            avg_box,
            text="متوسط مدة الإنجاز (أيام)",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["secondary"],
        ).pack(pady=(8, 0))

        self.avg_val_lbl = ctk.CTkLabel(
            avg_box,
            text="—",
            font=("Segoe UI", 20, "bold"),
            text_color=COLORS["primary"],
        )
        self.avg_val_lbl.pack(pady=(0, 8))

        delay_box = ctk.CTkFrame(
            metrics_row,
            fg_color="#FFFFFF",
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=10,
        )
        delay_box.grid(row=0, column=3, padx=8, sticky="ew")

        ctk.CTkLabel(
            delay_box,
            text="احتمال التأخير",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["secondary"],
        ).pack(pady=(8, 0))

        self.delay_val_lbl = ctk.CTkLabel(
            delay_box,
            text="—%",
            font=("Segoe UI", 20, "bold"),
            text_color=COLORS["primary"],
        )
        self.delay_val_lbl.pack(pady=(0, 8))

        self.risk_badge = ctk.CTkLabel(
            self.summary_card,
            text="  قيد التحليل  ",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["primary"],
            fg_color="#EBF3F5",
            corner_radius=10,
        )
        self.risk_badge.pack(pady=(0, 12))

        self.perf_card = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_card"],
            border_width=1,
            border_color=COLORS["border"],
            corner_radius=12,
        )
        self.perf_card.pack(fill="x", padx=50, pady=(0, 12))

        ctk.CTkLabel(
            self.perf_card,
            text="مقارنة أداء التنفيذ التسلسلي والمتوازي",
            font=("Segoe UI", 17, "bold"),
            text_color=COLORS["primary"],
        ).pack(pady=(12, 0))

        ctk.CTkLabel(
            self.perf_card,
            text="التنفيذ التسلسلي مقابل التنفيذ المتوازي",
            font=("Segoe UI", 12),
            text_color=COLORS["text_muted"],
        ).pack(pady=(0, 8))

        self.table_frame = ctk.CTkFrame(self.perf_card, fg_color="transparent")
        self.table_frame.pack(fill="x", padx=30, pady=(0, 12))

        for col in range(5):
            self.table_frame.grid_columnconfigure(col, weight=1)

        headers = [
            "احتمال الإنجاز في الموعد",
            "كفاءة المعالجة (Efficiency)",
            "معامل التسريع (Speedup)",
            "زمن التنفيذ (Tₚ)",
            "عدد العمليات (P)",
        ]
        for col, text in enumerate(headers):
            ctk.CTkLabel(
                self.table_frame,
                text=text,
                font=("Segoe UI", 13, "bold"),
                text_color=COLORS["secondary"],
            ).grid(row=0, column=col, padx=6, pady=(0, 6))

        bottom_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_main"], corner_radius=0)
        bottom_frame.pack(fill="x", padx=50, pady=(2, 16))

        self.edit_btn = ctk.CTkButton(
            bottom_frame,
            text="تعديل المهام وإعادة التحليل",
            font=("Segoe UI", 16, "bold"),
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            text_color="#FFFFFF",
            width=260,
            height=44,
            corner_radius=10,
            command=self.on_edit,
        )
        self.edit_btn.pack(side="left")

        self._closed = False
        threading.Thread(target=self._run_worker, daemon=True).start()

    def destroy(self):
        self._closed = True
        super().destroy()

    def _run_worker(self):
        try:
            rows, summary = run_parallel_benchmark(
                self.target_days,
                self.total_sims,
                self.tasks,
                worker_counts=(1, 2, 4),
            )
            if not self._closed:
                self.after(0, self._display_results, rows, summary)
        except Exception as e:
            if not self._closed:
                try:
                    self.after(0, self._show_error, str(e))
                except Exception:
                    pass

    def _show_error(self, message):
        if self._closed or not self.winfo_exists():
            return
        self.status_lbl.configure(
            text=f"حدث خطأ أثناء التحليل: {message}",
            text_color="#C9302C",
        )
    def _display_results(self, rows, summary):
        if self._closed or not self.winfo_exists():
            return
        prob_on_time = summary["prob_on_time"]
        prob_delay = summary["prob_delay"]
        avg_days = summary["avg_days"]
        min_days = summary["min_days"]
        max_days = summary["max_days"]
        target_days = summary["target_days"]
        total_sims = summary["total_sims"]

        self.status_lbl.configure(
            text=f"اكتمل التحليل بنجاح — عدد المحاكاة: {total_sims:,}",
            text_color="#2E8B57",
        )

        if prob_delay < 20:
            risk_text, risk_bg, risk_fg = "مخاطرة منخفضة بالتأخير", "#E6F4EA", "#1E7E34"
        elif prob_delay <= 50:
            risk_text, risk_bg, risk_fg = "مخاطرة متوسطة بالتأخير", "#FFF4E5", "#B76E00"
        else:
            risk_text, risk_bg, risk_fg = "مخاطرة مرتفعة بالتأخير", "#FDECEC", "#C9302C"

        self.prob_val_lbl.configure(text=f"{prob_on_time:.1f}%", text_color=risk_fg)
        self.delay_val_lbl.configure(text=f"{prob_delay:.1f}%", text_color=risk_fg)
        self.avg_val_lbl.configure(text=f"{avg_days:.1f}")
        self.min_val_lbl.configure(text=f"{min_days:.1f}")
        self.max_val_lbl.configure(text=f"{max_days:.1f}")
        self.prob_title_lbl.configure(
            text=f"احتمال إنجاز المشروع في الموعد المحدد (الهدف: {target_days:g} يوم)"
        )
        self.risk_badge.configure(
            text=f"  {risk_text}  ",
            fg_color=risk_bg,
            text_color=risk_fg,
        )

        for r_idx, row in enumerate(rows, start=1):
            row_bg = "#FFFFFF" if r_idx % 2 == 1 else "#F1F5F9"
            values = [
                f"{row['prob']:.1f}%",
                f"{row['efficiency']:.1f}%",
                f"{row['speedup']:.2f}x",
                f"{row['time']:.3f}",
                str(row["p"]),
            ]
            for c_idx, val in enumerate(values):
                cell = ctk.CTkLabel(
                    self.table_frame,
                    text=val,
                    font=("Segoe UI", 14, "bold" if c_idx in (2, 4) else "normal"),
                    text_color=COLORS["primary"],
                    fg_color=row_bg,
                    height=38,
                    corner_radius=6,
                )
                cell.grid(row=r_idx, column=c_idx, sticky="ew", padx=4, pady=3)