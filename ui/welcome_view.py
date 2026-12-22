import os
import customtkinter as ctk
from PIL import Image
from ui.theme import COLORS, FONTS


class WelcomeView(ctk.CTkFrame):
    def __init__(self, master, on_start):
        super().__init__(master, fg_color=COLORS["bg_main"], corner_radius=0)
        self.on_start = on_start

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        image_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_main"], corner_radius=0)
        image_frame.grid(row=0, column=0, sticky="nsew", padx=(30, 10), pady=30)
        image_frame.grid_rowconfigure(0, weight=1)
        image_frame.grid_columnconfigure(0, weight=1)

        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        img_path = os.path.join(base_dir, "assets", "welcome.png")
        if os.path.exists(img_path):
            pil_image = Image.open(img_path)
            self.welcome_img = ctk.CTkImage(
                light_image=pil_image,
                dark_image=pil_image,
                size=(540, 540),
            )
            img_label = ctk.CTkLabel(image_frame, image=self.welcome_img, text="")
            img_label.grid(row=0, column=0)
        else:
            fallback_lbl = ctk.CTkLabel(
                image_frame,
                text="ضع الصورة هنا:\nassets/welcome.png",
                font=FONTS["body"],
                text_color=COLORS["secondary"],
            )
            fallback_lbl.grid(row=0, column=0)

        content_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_main"], corner_radius=0)
        content_frame.grid(row=0, column=1, sticky="e", padx=(10, 50), pady=30)

        badge = ctk.CTkLabel(
            content_frame,
            text="  Project Planner  ",
            font=FONTS["badge"],
            text_color=COLORS["primary"],
            fg_color="#EBF3F5",
            corner_radius=12,
        )
        badge.pack(anchor="e", pady=(0, 14))

        title_lbl = ctk.CTkLabel(
            content_frame,
            text="إدارة أذكى لمشاريعك",
            font=FONTS["title"],
            text_color=COLORS["primary"],
            justify="right",
        )
        title_lbl.pack(anchor="e", pady=(0, 6))

        subtitle_lbl = ctk.CTkLabel(
            content_frame,
            text="خطّط لمشروعك بثقة\nواعرف فرص إنجازه في الوقت المحدد",
            font=FONTS["subtitle"],
            text_color=COLORS["secondary"],
            justify="right",
        )
        subtitle_lbl.pack(anchor="e", pady=(0, 18))

        desc_lbl = ctk.CTkLabel(
            content_frame,
            text=(
                "أدخل مهام مشروعك وحدد موعدك النهائي\n"
                "ودعنا نساعدك على تقدير مدة الإنجاز\n"
                "واكتشاف مخاطر التأخير قبل حدوثها" 
            ),
            font=FONTS["body"],
            text_color=COLORS["text_muted"],
            justify="right",
        )
        desc_lbl.pack(anchor="e", pady=(0, 30))

        start_btn = ctk.CTkButton(
            content_frame,
            text="ابدأ التخطيط  ←",
            font=FONTS["button"],
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_hover"],
            text_color="#FFFFFF",
            width=240,   
            height=54,   
            corner_radius=12,
            command=self.on_start,
        )
        start_btn.pack(anchor="e")