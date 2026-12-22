import customtkinter as ctk
from ui.theme import COLORS
from ui.welcome_view import WelcomeView
from ui.input_view import InputView
from ui.results_view import ResultsView

ctk.set_appearance_mode("light")


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Project Planner — إدارة أذكى لمشاريعك")
        self.configure(fg_color=COLORS["bg_main"])

        self.resizable(True, True)
        self.after(0, lambda: self.state("zoomed"))

        self.current_view = None
        self.show_welcome()

    def show_welcome(self):
        if self.current_view:
            self.current_view.destroy()
        self.current_view = WelcomeView(self, on_start=self.show_input)
        self.current_view.pack(fill="both", expand=True)

    def show_input(self):
        if self.current_view:
            self.current_view.destroy()
        self.current_view = InputView(
            self,
            on_back=self.show_welcome,
            on_run=self.show_results,
        )
        self.current_view.pack(fill="both", expand=True)

    def show_results(self, target_days, total_sims, tasks):
        if self.current_view:
            self.current_view.destroy()
        self.current_view = ResultsView(
            self,
            target_days=target_days,
            total_sims=total_sims,
            tasks=tasks,
            on_edit=self.show_input,
            on_home=self.show_welcome,
        )
        self.current_view.pack(fill="both", expand=True)


if __name__ == "__main__":
    app = App()
    app.mainloop()