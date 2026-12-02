from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Rutas relativas desde la carpeta scripts/
base_dir = Path(__file__).resolve().parent.parent
ruta_datos = base_dir / "datos" / "s02_treat_artritis.xlsx"
carpeta_graficos = base_dir / "graficos"
carpeta_graficos.mkdir(exist_ok=True)

df = pd.read_excel(ruta_datos, sheet_name="s02_treat_artritis")
sns.set_theme(style="whitegrid", palette="Set2")

# 1. Barras: Grupo_Edad y Sexo
plt.figure(figsize=(8, 5))
ax = sns.countplot(data=df, x="Grupo_Edad", hue="Sexo", order=sorted(df["Grupo_Edad"].unique()))
plt.title("Distribución de pacientes por Grupo de Edad y Sexo", fontsize=13, fontweight="bold")
plt.xlabel("Grupo de Edad")
plt.ylabel("Cantidad de pacientes")
for container in ax.containers:
    ax.bar_label(container, padding=3, fontsize=9)
plt.tight_layout()
plt.savefig(carpeta_graficos / "01_barras_grupo_edad_sexo.png", dpi=300)
plt.close()

# 2. Histograma: Edad
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Edad", bins=15, kde=True, color="#2b7bba")
plt.axvline(df["Edad"].mean(), color="red", linestyle="--", label=f"Media: {df['Edad'].mean():.1f} años")
plt.axvline(df["Edad"].median(), color="green", linestyle="-", label=f"Mediana: {df['Edad'].median():.1f} años")
plt.title("Histograma de Edad de los pacientes", fontsize=13, fontweight="bold")
plt.xlabel("Edad (años)")
plt.ylabel("Frecuencia")
plt.legend()
plt.tight_layout()
plt.savefig(carpeta_graficos / "02_histograma_edad.png", dpi=300)
plt.close()

# 3. Boxplot: CDAI según Biológicos
plt.figure(figsize=(8, 5))
sns.boxplot(data=df.dropna(subset=["CDAI", "Biologicos"]), x="Biologicos", y="CDAI")
plt.title("Diagrama de caja del índice CDAI según uso de Biológicos", fontsize=13, fontweight="bold")
plt.xlabel("Uso de Biológicos")
plt.ylabel("Puntaje CDAI")
plt.tight_layout()
plt.savefig(carpeta_graficos / "03_boxplot_cdai_biologicos.png", dpi=300)
plt.close()

# 4. Dispersión: Años de diagnóstico vs CDAI
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df.dropna(subset=["Anios_Dx", "CDAI"]), x="Anios_Dx", y="CDAI", hue="Sexo", alpha=0.75)
plt.title("Diagrama de dispersión: Años de diagnóstico vs. Puntaje CDAI", fontsize=13, fontweight="bold")
plt.xlabel("Años desde el diagnóstico (Anios_Dx)")
plt.ylabel("Puntaje CDAI")
plt.tight_layout()
plt.savefig(carpeta_graficos / "04_dispersion_anios_cdai.png", dpi=300)
plt.close()

# 5. Líneas: CDAI promedio por tramo de diagnóstico
df_line = df.dropna(subset=["Anios_Dx", "CDAI"]).copy()
df_line["Tramo_Dx"] = pd.cut(
    df_line["Anios_Dx"],
    bins=[0, 3, 6, 10, 15, 75],
    labels=["1-3 años", "4-6 años", "7-10 años", "11-15 años", ">15 años"],
)
line_summary = df_line.groupby("Tramo_Dx", observed=False)["CDAI"].mean().reset_index()

plt.figure(figsize=(8, 5))
sns.lineplot(data=line_summary, x="Tramo_Dx", y="CDAI", marker="o", linewidth=2.5, markersize=8, color="#2b7bba")
for idx, row in line_summary.iterrows():
    plt.text(idx, row["CDAI"] + 0.4, f"{row['CDAI']:.1f}", ha="center", fontsize=10, fontweight="bold")
plt.ylim(0, line_summary["CDAI"].max() + 4)
plt.title("Gráfico de líneas: Puntaje CDAI promedio según tiempo de diagnóstico", fontsize=13, fontweight="bold")
plt.xlabel("Tiempo desde el diagnóstico")
plt.ylabel("Promedio del puntaje CDAI")
plt.tight_layout()
plt.savefig(carpeta_graficos / "05_lineas_cdai_tiempo_dx.png", dpi=300)
plt.close()
