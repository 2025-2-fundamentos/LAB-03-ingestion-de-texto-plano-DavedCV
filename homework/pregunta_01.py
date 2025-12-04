"""
Escriba el codigo que ejecute la accion solicitada en cada pregunta.
"""

# pylint: disable=import-outside-toplevel


def pregunta_01():
    """
    Construya y retorne un dataframe de Pandas a partir del archivo
    'files/input/clusters_report.txt'. Los requierimientos son los siguientes:

    - El dataframe tiene la misma estructura que el archivo original.
    - Los nombres de las columnas deben ser en minusculas, reemplazando los
      espacios por guiones bajos.
    - Las palabras clave deben estar separadas por coma y con un solo
      espacio entre palabra y palabra.


    """
    import pandas as pd
    import re

    def normalize_keywords(keywords_list):
        keywords_str = " ".join(keywords_list)
        keywords_normalized = [
            re.sub(r"\s+", " ", kw.strip().rstrip("."))
            for kw in keywords_str.split(",")
            if kw.strip()
        ]
        return ", ".join(keywords_normalized)

    with open("files/input/clusters_report.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    column_names = [
        "cluster",
        "cantidad_de_palabras_clave",
        "porcentaje_de_palabras_clave",
        "principales_palabras_clave",
    ]

    data_start_idx = next(
        i + 1 for i, line in enumerate(lines) if line.strip().startswith("---")
    )

    clusters = []
    current_cluster = None
    current_keywords = []

    for line in lines[data_start_idx:]:
        line = line.strip()
        if not line:
            continue

        cluster_match = re.match(r"^\s*(\d+)\s+(\d+)\s+([\d,]+)\s*%\s*(.*)$", line)

        if cluster_match:
            if current_cluster is not None:
                current_cluster["principales_palabras_clave"] = normalize_keywords(
                    current_keywords
                )
                clusters.append(current_cluster)

            cluster_num = int(cluster_match.group(1))
            cantidad = int(cluster_match.group(2))
            porcentaje = float(cluster_match.group(3).replace(",", "."))
            keywords_start = cluster_match.group(4).strip()

            current_cluster = {
                "cluster": cluster_num,
                "cantidad_de_palabras_clave": cantidad,
                "porcentaje_de_palabras_clave": porcentaje,
            }
            current_keywords = [keywords_start] if keywords_start else []
        elif current_cluster is not None:
            current_keywords.append(line)

    if current_cluster is not None:
        current_cluster["principales_palabras_clave"] = normalize_keywords(
            current_keywords
        )
        clusters.append(current_cluster)

    df = pd.DataFrame(clusters)
    return df[column_names]
