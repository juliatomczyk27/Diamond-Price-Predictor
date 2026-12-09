import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from train import train_model
from currencies import convert_currency

def main():
    print("Training...")
    model = train_model()
    print("Model is ready")
    root = tk.Tk()
    root.title("Diamond Price Predictor")
    root.geometry("400x500")
    root.resizable(False, False)

    title = tk.Label(
        root,
        text="Diamond Price Predictor",
        font=("Yatra One", 18, "bold")
    )
    title.pack(pady=20)

    tk.Label(root, text="Carat:").pack()
    carat_entry = tk.Entry(root, width=25)
    carat_entry.pack(pady=5)

    tk.Label(root, text="Cut:").pack()
    cut_box = ttk.Combobox(
        root,
        values=["Fair", "Good", "Very Good", "Premium", "Ideal"],
        state="readonly",
        width=22
    )
    cut_box.pack(pady=5)
    cut_box.set("Ideal")

    tk.Label(root, text="Color:").pack()
    color_box = ttk.Combobox(
        root,
        values=["D", "E", "F", "G", "H", "I", "J"],
        state="readonly",
        width=22
    )
    color_box.pack(pady=5)
    color_box.set("G")

    tk.Label(root, text="Clarity:").pack()
    clarity_box = ttk.Combobox(
        root,
        values=["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"],
        state="readonly",
        width=22
    )
    clarity_box.pack(pady=5)
    clarity_box.set("VS1")

    tk.Label(root, text="Currency:").pack()
    currency_box = ttk.Combobox(
        root,
        values=["USD", "PLN", "EUR", "GBP","CHF"],
        state="readonly",
        width=22
    )
    currency_box.pack(pady=5)
    currency_box.set("USD")

    result_label = tk.Label(
        root,
        text="Estimated price will appear here",
        font=("Yatra One", 12, "bold")
    )
    result_label.pack(pady=20)

    def predict_price():
        try:
            carat = float(carat_entry.get().strip().replace(",", "."))

            if carat <= 0:
                raise ValueError

            new_diamond = pd.DataFrame([{
                "carat": carat,
                "cut": cut_box.get(),
                "color": color_box.get(),
                "clarity": clarity_box.get()
            }])

            price_usd = model.predict(new_diamond)[0]

            currency = currency_box.get()
            converted_price = convert_currency(price_usd, currency)

            result_label.config(
                text=f"Estimated price: {converted_price:,.2f} {currency}"
            )

        except ValueError:
            messagebox.showerror(
                "Invalid input",
                "Please enter a valid positive carat value."
            )

        except Exception as error:
            messagebox.showerror(
                "Currency conversion error",
                f"Could not convert currency: {error}"
            )

    predict_button = tk.Button(
        root,
        text="Predict Price",
        command=predict_price,
        width=20
    )
    predict_button.pack(pady=10)

    root.mainloop()
main()
