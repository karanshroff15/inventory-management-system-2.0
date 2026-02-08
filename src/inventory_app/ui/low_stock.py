# -*- coding: utf-8 -*-
import tkinter as tk

from .. import database


class LowStockMixin:
    def low_stock_screen(self):
        self.clear_main()

        colors = self._theme()
        tk.Label(self.main,text="Low Stock",font=("Segoe UI",20,"bold"),
                 bg=colors["panel_bg"],fg=colors["text"]).pack(pady=20)

        limit = getattr(database, "LOW_STOCK_LIMIT", 10)
        products = database.get_low_stock_products()

        if not products:
            tk.Label(self.main,text="No Low Stock Products",
                     bg=colors["panel_bg"],fg=colors["link"]).pack(pady=20)
            self._configure_keyboard(
                esc=self._go_home,
                ctrl_n=self._new_product
            )
            return

        tk.Label(self.main,text=f"Threshold: <= {limit}",
                 bg=colors["panel_bg"],fg=colors["muted"]).pack(pady=5)

        for p in products:
            tk.Label(self.main,text=f"{p[1]} | Qty: {p[5]} {p[3]}",
                     bg=colors["panel_bg"],fg=colors["danger"]).pack(pady=5)

        self._configure_keyboard(
            esc=self._go_home,
            ctrl_n=self._new_product
        )
