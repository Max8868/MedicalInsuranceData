import pandas as pd
from Orange.data.pandas_compat import table_from_frame

if in_data is None:
    # esse print aqui eu coloquei pois frequentemente esquecia de fazer o link entre o 'Select Columns' e o 'Python Script'
    print("Nenhum dado recebido. Conecte o File ao Python Script.")
else:
    df = pd.DataFrame(in_data.X, columns=[var.name for var in in_data.domain.attributes])

    for var in in_data.domain.attributes + in_data.domain.class_vars + in_data.domain.metas:
        if var.is_discrete:
            df[var.name] = [var.values[int(val)] if not pd.isna(val) else None
                            for val in df[var.name]]

    # deixei em grupos separados pois a lógica para separar eles antes do append ficou complexa de mais.
    numeric_cols = ["age", "income", "household_size", "dependents"]
    nominal_cols = ["sex", "region", "urban_rural", "marital_status", "employment_status"]
    ordinal_cols = ["education"]

    results = []

    for col in numeric_cols:
        if col in df.columns:
            moda = df[col].mode()
            moda_val = round(moda[0], 2) if not moda.empty else "N/A"
            results.append({
                "coluna": col,
                "tipo": "numérico",
                "min": round(float(df[col].min()), 2),
                "max": round(float(df[col].max()), 2),
                "media": round(df[col].mean(), 2),
                "mediana": round(df[col].median(), 2),
                "desvio_padrao": round(df[col].std(), 2),
                "moda": moda_val,
                "valores_distintos": df[col].nunique()
            })

    for col in nominal_cols:
        if col in df.columns:
            moda = df[col].mode()
            moda_val = str(moda[0]) if not moda.empty else "N/A"
            results.append({
                "coluna": col,
                "tipo": "nominal",
                "moda": moda_val,
                "valores_distintos": df[col].nunique(),
                "min": "N/A",
                "max": "N/A",
                "media": "N/A",
                "mediana": "N/A",
                "desvio_padrao": "N/A"
            })

    for col in ordinal_cols:
        if col in df.columns:
            moda = df[col].mode()
            moda_val = str(moda[0]) if not moda.empty else "N/A"
            results.append({
                "coluna": col,
                "tipo": "ordinal",
                "moda": moda_val,
                "valores_distintos": df[col].nunique(),
                "min": "N/A",
                "max": "N/A",
                "media": "N/A",
                "mediana": moda_val,
                "desvio_padrao": "N/A"
            })

    stats_df = pd.DataFrame(results, columns=[
        "coluna", "tipo", "moda", "valores_distintos",
        "min", "max", "media", "mediana", "desvio_padrao"
    ])

    # aqui eu precisei converter tudo para string pois o valor max de renda se transformava em notacao cienteifica
    stats_df = stats_df.astype(str)

    out_data = table_from_frame(stats_df)