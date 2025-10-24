import streamlit as st
from pdf2image import convert_from_bytes
from pptx import Presentation
import tempfile
import os
from PIL import Image
import base64


def pdf_to_pptx_with_aspect_ratio(pdf_bytes):
    """Converte PDF em PPTX mantendo o layout e proporção da imagem."""
    prs = Presentation()
    blank_slide = prs.slide_layouts[6]
    pages = convert_from_bytes(pdf_bytes, dpi=200)

    slide_width = prs.slide_width
    slide_height = prs.slide_height

    for i, page in enumerate(pages):
        slide = prs.slides.add_slide(blank_slide)

        # Salva imagem temporária
        img_path = tempfile.NamedTemporaryFile(
            delete=False, suffix=".png"
        ).name
        page.save(img_path, "PNG")

        # Tamanho real da imagem
        with Image.open(img_path) as img:
            img_width, img_height = img.size

        img_ratio = img_width / img_height
        slide_ratio = slide_width / slide_height

        # Calcula posicionamento mantendo proporção
        if img_ratio > slide_ratio:
            # Imagem mais "larga" que o slide
            width = slide_width
            height = width / img_ratio
            left = 0
            top = (slide_height - height) / 2
        else:
            # Imagem mais "alta" que o slide
            height = slide_height
            width = height * img_ratio
            top = 0
            left = (slide_width - width) / 2

        # Insere imagem centralizada com proporção original
        slide.shapes.add_picture(
            img_path, left, top, width=width, height=height
        )
        os.remove(img_path)

    return prs


def get_download_link(file_data, filename, file_type):
    b64 = base64.b64encode(file_data).decode()
    href = (
        f'<a href="data:application/{file_type};base64,{b64}" '
        f'download="{filename}">📥 Download {filename}</a>'
    )
    return href


def main():
    st.set_page_config(
        page_title="PDF → PowerPoint", page_icon="📑", layout="wide"
    )
    st.title(
        "📑 Converter PDF para PowerPoint mantendo proporção e layout"
    )

    uploaded_file = st.file_uploader("Envie seu PDF", type=["pdf"])

    if uploaded_file is not None:
        st.success(f"✅ Arquivo carregado: {uploaded_file.name}")

        if st.button("🔄 Converter para PowerPoint"):
            with st.spinner(
                "Convertendo páginas com layout e proporção..."
            ):
                pdf_bytes = uploaded_file.read()
                prs = pdf_to_pptx_with_aspect_ratio(pdf_bytes)

                # Salvar arquivo temporário
                temp_pptx = tempfile.NamedTemporaryFile(
                    delete=False, suffix=".pptx"
                )
                prs.save(temp_pptx.name)
                temp_pptx.close()

                with open(temp_pptx.name, "rb") as f:
                    pptx_data = f.read()
                os.unlink(temp_pptx.name)

                st.success("🎉 Conversão concluída com sucesso!")
                st.markdown(
                    get_download_link(
                        pptx_data,
                        f"{uploaded_file.name.replace('.pdf', '')}"
                        "_layout_preservado.pptx",
                        "vnd.openxmlformats-officedocument."
                        "presentationml.presentation",
                    ),
                    unsafe_allow_html=True,
                )

    st.markdown("---")
    st.markdown(
        "<p style='text-align:center;color:#777'>"
        "Feito com ❤️ em Streamlit</p>",
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
