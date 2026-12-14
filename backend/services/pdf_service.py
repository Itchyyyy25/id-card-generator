import asyncio

# import concurrent.futures
# from playwright.sync_api import sync_playwright
from weasyprint import HTML, CSS

# def _generate_pdf_sync(html_content: str, width_mm: float, height_mm: float, base_url: str) -> bytes:
#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=True)
#         page = browser.new_page(viewport={"width": 505, "height": 387})
#         page.emulate_media(media="print")

#         # Navigate to base URL first so relative assets resolve correctly
#         page.goto(base_url)

#         # Then set the content
#         page.set_content(html_content, wait_until="networkidle")
#         page.evaluate("document.fonts.ready")

#         pdf_binary = page.pdf(
#             width=f"{width_mm}mm",
#             height=f"{height_mm}mm",
#             print_background=True,
#             margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"}
#         )

#         browser.close()
#         return pdf_binary


async def generate_pdf(
    html_content: str, width_mm: float, height_mm: float, base_url: str
) -> bytes:
    # Page size AND card size both come from width_mm / height_mm
    # (CARD_WIDTH_MM / CARD_HEIGHT_MM in routers/pdf.py), so there is one source of truth.
    # !important is required: stylesheets passed here rank below the page's own
    # CSS (css/card.css) unless marked important.
    size_css = (
        f"@page {{ size: {width_mm}mm {height_mm}mm; margin: 0; }} "
        f"html.pdf-mode, html.pdf-mode body {{ width: {width_mm}mm !important; }} "
        f"#card-front, #card-back {{ width: {width_mm}mm !important; height: {height_mm}mm !important; }}"
    )
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(
        None,
        lambda: HTML(string=html_content, base_url=base_url).write_pdf(
            presentational_hints=True,
            stylesheets=[CSS(string=size_css)],
        ),
    )
