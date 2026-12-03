from datetime import datetime
import pandas as pd


def run_pipeline():
  df = pd.read_csv("cleaned_superstore.csv")

  df.drop_duplicates(inplace=True)
  df["Order Date"] = pd.to_datetime(df["Order Date"], format="mixed")
  df.dropna(subset=["Sales", "Profit"], inplace=True)

  df.to_csv("processed_superstore.csv", index=False)

  kpis = pd.DataFrame({
      "Run_Date": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
      "Total_Sales": [round(df["Sales"].sum(), 2)],
      "Total_Profit": [round(df["Profit"].sum(), 2)],
      "Avg_Order_Value": [round(df["Sales"].mean(), 2)],
      "Total_Orders": [df["Order ID"].nunique()],
      "Avg_Discount": [round(df["Discount"].mean(), 4)],
  })

  with pd.ExcelWriter(
      "Superstore_KPI_Report.xlsx", engine="openpyxl"
  ) as writer:
    kpis.to_excel(writer, sheet_name="Summary_KPIs", index=False)
    df.groupby("Category")[["Sales", "Profit"]].sum().to_excel(
        writer, sheet_name="Category_Breakdown"
    )

  print("Pipeline executed successfully!")


if __name__ == "__main__":
  run_pipeline()
