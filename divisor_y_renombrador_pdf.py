import re
import shutil
from pathlib import Path
from pypdf import PdfReader

CARPETA_ENTRADA = Path("ejemplos_comprobantes")
CARPETA_SALIDA = Path("comprobantes_ordenados")


def extraer_texto_pdf(ruta_pdf: Path) -> str:
    """Extrae el texto de todas las páginas de un archivo PDF."""
    lector = PdfReader(str(ruta_pdf))
    partes = []
    for pagina in lector.pages:
        texto = pagina.extract_text()
        if texto:
            partes.append(texto)
    return "\n".join(partes)


def detectar_fecha_y_mes(texto: str) -> tuple[str, str]:
    """Busca una fecha DD/MM/AAAA o AAAA-MM-DD y devuelve (carpeta_anio_mes, fecha_limpia)."""
    patron_latam = re.search(r"\b(\d{2})[/-](\d{2})[/-](\d{4})\b", texto)
    if patron_latam:
        dia, mes, anio = patron_latam.groups()
        return f"{anio}-{mes}", f"{anio}-{mes}-{dia}"

    patron_iso = re.search(r"\b(\d{4})[/-](\d{2})[/-](\d{2})\b", texto)
    if patron_iso:
        anio, mes, dia = patron_iso.groups()
        return f"{anio}-{mes}", f"{anio}-{mes}-{dia}"

    return "sin_fecha", "fecha_desconocida"


def detectar_emisor(texto: str) -> str:
    """Intenta detectar el proveedor o razón social en las primeras líneas."""
    for linea in texto.splitlines():
        limpia = linea.strip()
        if len(limpia) >= 4 and not limpia.lower().startswith(
            ("fecha", "cuit", "factura", "total", "nro")
        ):
            limpia = re.sub(r'[\\/:*?"<>|]+', "", limpia)
            limpia = re.sub(r"\s+", "_", limpia)
            return limpia[:35]
    return "proveedor_generico"


def organizar_pdfs(entrada: Path, salida: Path) -> None:
    """Recorre los PDFs de entrada y los copia renombrados a carpetas por año-mes."""
    if not entrada.exists():
        print(f"No existe la carpeta de entrada: {entrada}")
        return

    archivos_pdf = list(entrada.glob("*.pdf"))
    if not archivos_pdf:
        print("No se encontraron archivos PDF para procesar.")
        return

    salida.mkdir(parents=True, exist_ok=True)

    for pdf in archivos_pdf:
        texto = extraer_texto_pdf(pdf)
        carpeta_ym, fecha_iso = detectar_fecha_y_mes(texto)
        emisor = detectar_emisor(texto)

        destino_dir = salida / carpeta_ym
        destino_dir.mkdir(parents=True, exist_ok=True)

        nuevo_nombre = f"{fecha_iso}_{emisor}_{pdf.stem}.pdf"
        destino_archivo = destino_dir / nuevo_nombre

        shutil.copy2(pdf, destino_archivo)
        print(f"[OK] {pdf.name} -> {destino_archivo}")


if __name__ == "__main__":
    organizar_pdfs(CARPETA_ENTRADA, CARPETA_SALIDA)